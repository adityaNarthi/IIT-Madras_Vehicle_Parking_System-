from flask import Blueprint, request, jsonify
from backend.application.database import db
from backend.application.models import User, ParkingLot, ParkingSpot,Reservation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import IntegrityError
from backend.application.models import ParkingLot, ParkingSpot
from flask import request, jsonify
from backend.application.extensions import cache


admin_bp_bookings = Blueprint('adminviewbookings', __name__, url_prefix='/admin')


@admin_bp_bookings.route('/api/bookings', methods=['GET'])
def get_all_bookings():
    reservations = Reservation.query.order_by(Reservation.parking_timestamp.desc()).all()

    booking_list = []
    for r in reservations:
        booking_list.append({
            'reservation_id': r.reservation_id,
            'user': {
                'name': r.user.username,
                'email': r.user.email
            },
            'spot_id': r.spot_id,
            'lot_name': r.spot.lot.prime_location_name,
            'vehicle_number': r.vehicle_number,
            'start_time': r.parking_timestamp.isoformat(),
            'end_time': r.leaving_timestamp.isoformat() if r.leaving_timestamp else None,
            'status': 'Active' if r.leaving_timestamp is None else 'Expired',
            'cost': r.parking_cost
        })


    return jsonify({'bookings': booking_list})



