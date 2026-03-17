from flask import Blueprint, request, jsonify
from backend.application.database import db
from backend.application.models import User, ParkingLot, ParkingSpot,Reservation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import IntegrityError
from backend.application.models import ParkingLot, ParkingSpot
from flask import request, jsonify
from backend.application.extensions import cache


admin_bp_Dashboard = Blueprint('adminDashboard', __name__, url_prefix='/admin')





@admin_bp_Dashboard.route('/api/dashboard/summary', methods=['GET'])
def dashboard_summary():
    from sqlalchemy import func
    total_users = User.query.count()
    total_bookings = Reservation.query.count()
    total_active_lots = ParkingLot.query.filter(ParkingLot.status!="X").count()
    total_lots = ParkingLot.query.count()
    active_bookings = Reservation.query.filter(Reservation.leaving_timestamp.is_(None)).count()
    expired_bookings = total_bookings - active_bookings

    
    revenue_per_day = (
        db.session.query(
            func.date(Reservation.parking_timestamp).label('day'),
            func.sum(Reservation.parking_cost).label('revenue'),
            func.count().label('bookings')
        )
        .filter(Reservation.parking_timestamp >= func.current_date() - func.cast(7, db.Integer))
        .group_by('day')
        .order_by('day')
        .all()
    )

   
    total_slots = ParkingSpot.query.filter(ParkingSpot.status.in_(['A', 'O'])).count()
    print(total_slots)
    occupied = ParkingSpot.query.filter_by(status='O').count()

    
    bookings_by_lot = (
        db.session.query(
            ParkingLot.prime_location_name,
            func.count(Reservation.reservation_id)
        )
        .join(ParkingSpot, ParkingSpot.lot_id == ParkingLot.lot_id)
        .join(Reservation, Reservation.spot_id == ParkingSpot.spot_id)
        .group_by(ParkingLot.lot_id)
        .all()
    )

    return jsonify({
        'total_users': total_users,
        'total_bookings': total_bookings,
        'active_bookings': active_bookings,
        'expired_bookings': expired_bookings,
        'total_lots': total_lots,
        'total_active_lots':total_active_lots,
        'revenue_per_day': [
            {'day': str(r.day), 'revenue': float(r.revenue or 0), 'bookings': int(r.bookings)}
            for r in revenue_per_day
        ],
        'occupied_slots': occupied,
        'total_slots': total_slots,
        'bookings_by_lot': [
            {'lot': name, 'count': count}
            for name, count in bookings_by_lot
        ]
    })
