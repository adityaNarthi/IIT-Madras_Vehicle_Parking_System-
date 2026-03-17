from flask import Blueprint, render_template, redirect, url_for, session,request,flash,jsonify
from backend.application.models import User,ParkingLot, ParkingSpot, Reservation
from backend.application.database import db
from datetime import datetime,date,timedelta
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func
from collections import defaultdict
from backend.application.extensions import cache
from pytz import timezone
user_bp = Blueprint('user', __name__, url_prefix='/user')


@user_bp.route('/api/lots', methods=['GET'])
@cache.cached(timeout=300, key_prefix="public_lots")
def get_public_lots():
    print("hi from db")

    lots = ParkingLot.query.filter(ParkingLot.status != 'X').all()

    visible_lots = []

    for lot in ParkingLot.query.all():
        spots = ParkingSpot.query.filter_by(lot_id=lot.lot_id).all()

        # Exclude soft-deleted lots (all spots marked as 'X')
        if all(spot.status == 'X' for spot in spots):
            continue

        visible_lots.append({
            'id': lot.lot_id,
            'name': lot.prime_location_name,
            'address': lot.address,
            'pin_code': lot.pin_code,
            'slots': len([s for s in spots if s.status != 'X']),
            'price': lot.price_per_hour
        })


    return jsonify({'lots': visible_lots})



@user_bp.route('/api/lots/<int:lot_id>', methods=['GET'])
def get_lot_by_id(lot_id):

    lot = ParkingLot.query.get(lot_id)
    if not lot:
        return jsonify({"message": "Parking lot not found"}), 404

    # Return required fields
    return jsonify({
        "lot_id": lot.lot_id,
        "prime_location_name": lot.prime_location_name,
        "pin_code": lot.pin_code,
        "price_per_hour": lot.price_per_hour,
        "address": lot.address
    }), 200


@user_bp.route('/api/bookings/<username>', methods=['GET'])
@jwt_required()
def get_user_bookings(username):
    try:
        # Verify that the JWT identity matches the username in the route
        jwt_username = get_jwt_identity()
        if jwt_username != username:
            return jsonify({"message": "Unauthorized access"}), 403

        user = User.query.filter_by(username=username).first()
        if not user:
            return jsonify({"message": "User not found"}), 404

        # Get all reservations for the user
        reservations = Reservation.query.filter_by(user_id=user.user_id).all()

        bookings_data = []
        for r in reservations:
            lot = ParkingLot.query.join(ParkingSpot).filter(ParkingSpot.spot_id == r.spot_id).first()

            bookings_data.append({
                "reservation_id": r.reservation_id,
                "spot_id": r.spot_id,
                "lot_name": lot.prime_location_name if lot else "Unknown",
                "parking_timestamp": r.parking_timestamp.isoformat(),
                "leaving_timestamp": r.leaving_timestamp.isoformat() if r.leaving_timestamp else None,
                "parking_cost": r.parking_cost,
                "vehicle_number": r.vehicle_number
            })

        return jsonify({"bookings": bookings_data}), 200

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"message": f"Error fetching bookings: {str(e)}"}), 500


@user_bp.route('/api/release/<int:reservation_id>', methods=['POST'])
@jwt_required()
def release_slot(reservation_id):
    try:
        username = get_jwt_identity()
        user = User.query.filter_by(username=username).first()
        if not user:
            return jsonify({"message": "Unauthorized user"}), 403

        reservation = Reservation.query.get(reservation_id)
        if not reservation or reservation.user_id != user.user_id:
            return jsonify({"message": "Booking not found or access denied"}), 404

        if reservation.leaving_timestamp:
            return jsonify({"message": "Slot already released"}), 400
        
        ist = timezone('Asia/Kolkata')
        reservation.leaving_timestamp = datetime.now(ist)

        # Fetch lot price
        spot = ParkingSpot.query.get(reservation.spot_id)
        lot = ParkingLot.query.get(spot.lot_id)
        reservation.parking_cost = reservation.calculate_cost(lot.price_per_hour)

        # Free the spot
        spot.status = 'A'

        db.session.commit()
        cache_key = f"user_dashboard::{username}"
        cache.delete(cache_key)

        return jsonify({"message": "Slot released successfully"}), 200

    except Exception as e:
        import traceback
        traceback.print_exc()
        db.session.rollback()
        return jsonify({"message": f"Error releasing slot: {str(e)}"}), 500
