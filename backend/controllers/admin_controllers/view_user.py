from flask import Blueprint, request, jsonify
from backend.application.database import db
from backend.application.models import User, ParkingLot, ParkingSpot,Reservation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import IntegrityError
from backend.application.models import ParkingLot, ParkingSpot
from flask import request, jsonify
from backend.application.extensions import cache


admin_bp_viewUser = Blueprint('adminUser', __name__, url_prefix='/admin')





#view user specific data
@admin_bp_viewUser.route('/api/users/<int:user_id>', methods=['GET'])
def get_user_details(user_id):
    user = User.query.get_or_404(user_id)

    bookings = Reservation.query.filter_by(user_id=user_id).order_by(Reservation.parking_timestamp.desc()).all()

    return jsonify({
        'user': {
            'user_id': user.user_id,
            'username': user.username,
            'email': user.email,
            'phone': user.phone_num,
            'is_admin': user.is_admin
        },
        'bookings': [
            {
                'reservation_id': b.reservation_id,
                'spot_id': b.spot_id,
                'lot_name': b.spot.lot.prime_location_name,
                'vehicle_number': b.vehicle_number,
                'start_time': b.parking_timestamp.isoformat(),
                'end_time': b.leaving_timestamp.isoformat() if b.leaving_timestamp else None,
                'status': 'Active' if b.leaving_timestamp is None else 'Expired',
                'cost': b.parking_cost
            }
            for b in bookings
        ]
    })
