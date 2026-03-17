from flask import Blueprint, render_template, redirect, url_for, session,request,flash,jsonify
from backend.application.models import User,ParkingLot, ParkingSpot, Reservation
from backend.application.database import db
from datetime import datetime,date,timedelta
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func
from collections import defaultdict
from backend.application.extensions import cache
import pytz

user_bp_dashboard = Blueprint('userDashboard', __name__, url_prefix='/user')

def user_dashboard_cache_key():
    key = f"user_dashboard::{get_jwt_identity()}"
    return key

@user_bp_dashboard.route('/api/dashboard', methods=['GET'])
@jwt_required()
@cache.cached(timeout=300, key_prefix=user_dashboard_cache_key)
def user_dashboard():
    print("no cache")
    username = get_jwt_identity()
    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({"message": "Unauthorized"}), 403

    # Use India timezone consistently
    india_tz = pytz.timezone('Asia/Kolkata')
    now = datetime.now(india_tz)  # Use India time instead of UTC
    one_week_ago = now - timedelta(days=7)

    bookings = Reservation.query.filter_by(user_id=user.user_id).all()
    recent_bookings = [b for b in bookings if b.parking_timestamp.date() >= one_week_ago.date()]

    total_bookings = len(bookings)
    active_bookings = [b for b in bookings if not b.leaving_timestamp]
    expired_bookings = [b for b in bookings if b.leaving_timestamp]
    total_spent = sum((b.parking_cost or 0) for b in bookings)

    # Booking activity: last 7 days by date
    bookings_per_day = defaultdict(int)
    for b in recent_bookings:
        
        if b.parking_timestamp.tzinfo is None:
            
            booking_time = india_tz.localize(b.parking_timestamp)
        else:
            
            booking_time = b.parking_timestamp.astimezone(india_tz)
        
        day_str = booking_time.strftime("%Y-%m-%d")
        bookings_per_day[day_str] += 1

    booking_activity = []
    for i in range(7):
        day_date = (now - timedelta(days=i)).date()
        day_str = day_date.strftime("%Y-%m-%d")
        weekday = day_date.strftime("%a")  # Short weekday name
        
        booking_activity.append({
            "day": day_str,
            "weekday": weekday,
            "day_num": day_date.day,
            "count": bookings_per_day[day_str]
        })
    
    booking_activity.reverse()  # Oldest to newest

    # Spending and frequency by lot
    spending_by_lot = defaultdict(float)
    frequency_by_lot = defaultdict(int)

    for b in bookings:
        if b.spot and b.spot.lot:
            lot_name = b.spot.lot.prime_location_name
            spending_by_lot[lot_name] += (b.parking_cost or 0)
            frequency_by_lot[lot_name] += 1

    # Weekly spending by lot
    weekly_spending_by_lot = defaultdict(float)
    for b in recent_bookings:
        if b.spot and b.spot.lot:
            lot_name = b.spot.lot.prime_location_name
            weekly_spending_by_lot[lot_name] += (b.parking_cost or 0)

    weekly_spending_list = [{"lot": lot, "amount": round(amount, 2)} for lot, amount in weekly_spending_by_lot.items()]
    overall_spending_distribution = [{"lot": lot, "amount": round(amount, 2)} for lot, amount in spending_by_lot.items()]
    most_spent_lot = max(spending_by_lot.items(), key=lambda x: x[1], default=(None, 0))[0]
    most_frequent_lot = max(frequency_by_lot.items(), key=lambda x: x[1], default=(None, 0))[0]

    return jsonify({
        "total_bookings": total_bookings,
        "active_bookings": len(active_bookings),
        "expired_bookings": len(expired_bookings),
        "total_spent": round(total_spent, 2),
        "bookings_per_day": booking_activity,
        "spending_by_lot": overall_spending_distribution,  # for pie chart
        "weekly_spending_by_lot": weekly_spending_list,    # for bar chart
        "most_spent_lot": most_spent_lot,
        "most_frequent_lot": most_frequent_lot
    })