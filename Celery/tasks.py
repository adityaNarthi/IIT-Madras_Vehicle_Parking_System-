from Celery.celery_app import celery
from backend.application import create_app
from backend.application.database import db
from backend.application.models import Reservation, User
from Mails.mail import send_email
from datetime import datetime,time
import os
import pandas as pd
from backend.application.models import Reservation, User, MonthlyReport
from jinja2 import Environment, FileSystemLoader
import os
import pdfkit


app = create_app() 

@celery.task
def send_daily_reminders():
    with app.app_context():
        today = datetime.today().date()
        start_of_day = datetime.combine(today, time.min)
        end_of_day = datetime.combine(today, time.max)

        # Filter only regular users
        users = User.query.filter(User.is_admin == False).all()  

        count = 0

        for user in users:
            has_booking = Reservation.query.filter(
                Reservation.user_id == user.user_id,
                Reservation.parking_timestamp.between(start_of_day, end_of_day)
            ).first()

            if not has_booking:
                message = f"""
                <p>Hi {user.username},</p>
                <p>This is your daily reminder to book a parking spot if needed today.</p>
                """
                send_email(user.email, "Daily Parking Reminder", message)
                count += 1

        return f"{count} reminders sent."



@celery.task(name='Celery.tasks.export_user_data')
def export_user_data(user_id):
    with app.app_context():
        try:
            user = db.session.get(User, user_id)
            if not user:
                return {"status": "FAILURE", "error": "User not found"}

            reservations = Reservation.query.filter_by(user_id=user_id).all()

            data = [{
    "reservation_id": r.reservation_id, 
    "user": r.user.username,
    "lot": r.spot.lot.prime_location_name if r.spot and r.spot.lot else "",
    "spot_id": r.spot.spot_id if r.spot else "",
    "start_time": r.parking_timestamp,
    "end_time": r.leaving_timestamp,
    "cost": r.parking_cost,
    "vehicle_number": r.vehicle_number
} for r in reservations]


            df = pd.DataFrame(data)

            EXPORT_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'exports')
            EXPORT_FOLDER = os.path.abspath(EXPORT_FOLDER) 
            os.makedirs(EXPORT_FOLDER, exist_ok=True)

            filename = f"user_export_{user.username}_{int(datetime.utcnow().timestamp())}.csv"
            filepath = os.path.join(EXPORT_FOLDER, filename)

            df.to_csv(filepath, index=False)

            return {"status": "SUCCESS", "filename": filename}
        except Exception as e:
            return {"status": "FAILURE", "error": str(e)}


@celery.task
def send_monthly_activity_reports():
    from sqlalchemy import extract
    from collections import Counter

    with app.app_context():
        today = datetime.today()
        this_month = today.month
        this_year = today.year

        users = User.query.filter(User.is_admin == False).all()
        count = 0

        for user in users:
            reservations = Reservation.query.filter(
                Reservation.user_id == user.user_id,
                extract('month', Reservation.parking_timestamp) == this_month,
                extract('year', Reservation.parking_timestamp) == this_year
            ).all()

            if not reservations:
                continue  # skip users with no bookings

            total_spent = sum(r.parking_cost or 0 for r in reservations)

            lot_names = []
            for r in reservations:
                if r.spot and r.spot.lot:
                    lot_names.append(r.spot.lot.prime_location_name)

            most_used_lot = Counter(lot_names).most_common(1)
            most_used_lot_name = most_used_lot[0][0] if most_used_lot else "N/A"

            # Save to MonthlyReport table
            report = MonthlyReport(
                user_id=user.user_id,
                month=today.strftime("%B %Y"),
                total_bookings=len(reservations),
                total_spent=total_spent,
                most_used_lot=most_used_lot_name
            )
            db.session.add(report)

            # Email content
            html = f"""
            <h2>Monthly Parking Summary – {today.strftime('%B %Y')}</h2>
            <p>Hello {user.username},</p>
            <ul>
                <li><strong>Total Reservations:</strong> {len(reservations)}</li>
                <li><strong>Total Spent:</strong> ₹{total_spent:.2f}</li>
                <li><strong>Most Used Lot:</strong> {most_used_lot_name}</li>
            </ul>
            <p>Thanks for using the parking system!</p>
            """

            pdf_filename = f"{user.username}_monthly_report_{today.strftime('%Y_%m')}.pdf"
            pdf_path = generate_pdf_from_html(user, reservations, total_spent, most_used_lot_name, today.strftime('%B %Y'))


            send_email(user.email, "Your Monthly Parking Summary", html, attachment_path=pdf_path)

            count += 1

        db.session.commit()
        return f"Monthly reports sent to {count} users."


def generate_pdf_from_html(user, reservations, total_spent, most_used_lot, month_year):
    
    template_dir = os.path.join(os.path.dirname(__file__), 'templates')
    env = Environment(loader=FileSystemLoader(template_dir))
    template = env.get_template('monthly_report.html')

    # Build reservation rows
    table_rows = ""
    for r in reservations:
        table_rows += f"""
            <tr>
                <td>{r.reservation_id}</td>
                <td>{r.parking_timestamp.strftime('%Y-%m-%d %H:%M')}</td>
                <td>{r.leaving_timestamp.strftime('%Y-%m-%d %H:%M') if r.leaving_timestamp else "N/A"}</td>
                <td>{r.spot.lot.prime_location_name if r.spot and r.spot.lot else 'N/A'}</td>
                <td>{r.spot.spot_id if r.spot else 'N/A'}</td>
                <td>₹{r.parking_cost or 0:.2f}</td>
            </tr>
        """

    
    html = template.render(
        username=user.username,
        month_year=month_year,
        table_rows=table_rows,
        total_reservations=len(reservations),
        total_spent=f"{total_spent:.2f}",
        most_used_lot=most_used_lot,
        year=month_year[-4:]
    )

    filename = f"{user.username}_monthly_report_{month_year.replace(' ', '_')}.pdf"
    EXPORT_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'exports')
    os.makedirs(EXPORT_FOLDER, exist_ok=True)
    filepath = os.path.abspath(os.path.join(EXPORT_FOLDER, filename))

    pdfkit.from_string(html, filepath)
    return filepath