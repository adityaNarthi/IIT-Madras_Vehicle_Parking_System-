from flask import Blueprint, request, jsonify
from backend.application.database import db
from backend.application.models import User, ParkingLot, ParkingSpot,Reservation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import IntegrityError
from backend.application.models import ParkingLot, ParkingSpot
from flask import request, jsonify
from backend.application.extensions import cache


admin_bp_viewslot = Blueprint('adminSlots', __name__, url_prefix='/admin')

@admin_bp_viewslot.route('/api/slots/<int:slot_id>', methods=['GET'])
def get_slot_details(slot_id):
    spot = ParkingSpot.query.get(slot_id)
    if not spot:
        return jsonify({'message': 'Slot not found'}), 404

    latest_reservation = (
        Reservation.query.filter_by(spot_id=slot_id)
        .order_by(Reservation.parking_timestamp.desc())
        .first()
    )

    data = {
        'spot_id': spot.spot_id,
        'status': spot.status,
    }

    if latest_reservation:
        user = latest_reservation.user
        data['reservation'] = {
            'user': {
                'name': user.username,
                'email': user.email,
                'phone': user.phone_num
            },
            'vehicle_number': latest_reservation.vehicle_number,
            'parking_timestamp': latest_reservation.parking_timestamp.isoformat(),
            'leaving_timestamp': latest_reservation.leaving_timestamp.isoformat() if latest_reservation.leaving_timestamp else None,
            
        }

    return jsonify(data)