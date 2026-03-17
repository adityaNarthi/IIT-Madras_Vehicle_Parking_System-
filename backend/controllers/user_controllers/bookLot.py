from flask import Blueprint, render_template, redirect, url_for, session,request,flash,jsonify
from backend.application.models import User,ParkingLot, ParkingSpot, Reservation
from backend.application.database import db
from datetime import datetime,date,timedelta
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func
from collections import defaultdict
from backend.application.extensions import cache
from datetime import datetime
from pytz import timezone

user_bp_bookLot = Blueprint('userLot', __name__, url_prefix='/user')


@user_bp_bookLot.route('/api/book/<int:lot_id>', methods=['POST'])
@jwt_required()
def book_lot(lot_id):
    try:
        print("Starting book_lot function")
        
        # Get and validate request data
        data = request.get_json()
        print(f"Received data: {data}")
        
        if not data or "vehicle_number" not in data:
            return jsonify({"message": "Vehicle number is required"}), 400

        vehicle_number = data["vehicle_number"]
        print(f"Vehicle number: {vehicle_number}")

       
        username = get_jwt_identity()
        print(f"Username from JWT: {username}")
        
        if not username:
            print("No username found in token")
            return jsonify({"message": "Invalid token"}), 401

        user = User.query.filter_by(username=username).first()
        if not user:
            print(f"User not found: {username}")
            return jsonify({"message": "User not found"}), 404

        print(f"Found user: {user.username}")

        
        lot = ParkingLot.query.get(lot_id)
        if not lot:
            print(f"Parking lot not found: {lot_id}")
            return jsonify({"message": "Parking lot not found"}), 404

        print(f"Found lot: {lot.prime_location_name}")

        # Find available spot
        available_spot = ParkingSpot.query.filter_by(lot_id=lot_id, status='A').first()
        if not available_spot:
            print(f"No available spots in lot: {lot_id}")
            return jsonify({"message": "No available spots in this lot"}), 400

        print(f"Found available spot: {available_spot.spot_id}")

        # Update spot status
        available_spot.status = 'O'
        ist = timezone('Asia/Kolkata')

        # Create reservation
        reservation = Reservation(
            user_id=user.user_id,
            spot_id=available_spot.spot_id,
            parking_timestamp = datetime.now(ist),
            vehicle_number=vehicle_number
        )

        db.session.add(reservation)
        db.session.commit()

 
        cache_key = f"user_dashboard::{username}"
        cache.delete(cache_key)

        

        print("Reservation created successfully")

        return jsonify({
            "message": "Reservation successful",
            "lot": lot.prime_location_name,
            "pincode": lot.pin_code,
            "slot_number": available_spot.spot_id,
            "vehicle_number": vehicle_number,
            "timestamp": reservation.parking_timestamp.isoformat()
        }), 201

    except Exception as e:
        print(f"Error in book_lot: {str(e)}")
        import traceback
        traceback.print_exc()
        db.session.rollback()
        return jsonify({"message": f"Internal server error: {str(e)}"}), 500
    
