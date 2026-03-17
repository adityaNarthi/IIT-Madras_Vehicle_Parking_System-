from flask import Blueprint, request, jsonify
from backend.application.database import db
from backend.application.models import User, ParkingLot, ParkingSpot,Reservation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.exc import IntegrityError
from backend.application.models import ParkingLot, ParkingSpot
from flask import request, jsonify
from backend.application.extensions import cache

# Register the Blueprint
admin_bp_lots = Blueprint('adminLots', __name__, url_prefix='/admin')

# -------------------------
# 1. GET all parking lots
# -------------------------
@admin_bp_lots.route('/api/lots', methods=['GET'])
def get_all_lots():
    lots = ParkingLot.query.all()
    return jsonify({
        'lots': [
            {
                'id': lot.lot_id,
                'name': lot.prime_location_name,
                'location': lot.address,
                'pin_code': lot.pin_code,
                'slots': lot.number_of_spots,
                'price': lot.price_per_hour,
                'active': lot.number_of_spots > 0,
                'status':lot.status
            }
            for lot in lots
        ]
    })

# -------------------------
# 2. DELETE a parking lot
# -------------------------
@admin_bp_lots.route('/api/lots/<int:lot_id>', methods=['DELETE'])
def delete_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)

    # Check if any spot is still occupied
    occupied_spots = ParkingSpot.query.filter_by(lot_id=lot_id, status='O').count()
    if occupied_spots > 0:
        return jsonify({'error': 'Cannot delete lot. Some spots are still occupied.'}), 400

    # Mark lot as deleted (status = 'X')
    lot.status = 'X'

    # Mark all spots in this lot as deleted (status = 'X')
    spots = ParkingSpot.query.filter_by(lot_id=lot_id).all()
    for spot in spots:
        spot.status = 'X'

    db.session.commit()

    return jsonify({'message': 'Parking lot marked as deleted (soft delete)'}), 200

# -------------------------
# 3. POST - Create a new parking lot
# -------------------------
@admin_bp_lots.route('/api/lots', methods=['POST'])
def create_lot():
    data = request.json
    existing_lot = ParkingLot.query.filter_by(prime_location_name=data['prime_location_name']).first()
    if existing_lot:
        return jsonify({"error": "Lot name already exists"}), 409
    # Create lot
    new_lot = ParkingLot(
        prime_location_name=data.get('prime_location_name'),
        address=data.get('address'),
        pin_code=data.get('pin_code'),
        number_of_spots=data.get('number_of_spots'),
        price_per_hour=data.get('price_per_hour')
    )
    db.session.add(new_lot)
    db.session.commit()
    cache.delete("public_lots")
    # Create empty spots
    for _ in range(new_lot.number_of_spots):
        spot = ParkingSpot(lot_id=new_lot.lot_id, status='A')
        db.session.add(spot)

    db.session.commit()
    return jsonify({'message': 'Lot created successfully'}), 201


@admin_bp_lots.route('/api/lots/<int:lot_id>', methods=['GET'])
def get_single_lot(lot_id):
    print("this is viewing a single lot")

    lot = ParkingLot.query.get_or_404(lot_id)

    slots = ParkingSpot.query.filter_by(lot_id=lot_id).filter(ParkingSpot.status != 'X').all()

    # Check availability
    any_available = any(spot.status == 'A' for spot in slots)

    return jsonify({
        'lot': {
            'id': lot.lot_id,
            'name': lot.prime_location_name,
            'address': lot.address,
            'pin_code': lot.pin_code,
            'number_of_spots': lot.number_of_spots,
            'price_per_hour': lot.price_per_hour,
            'status': lot.status, 
            'active': any_available,
            'slots': [
                {
                    'id': spot.spot_id,
                    'status': spot.status
                } for spot in slots
            ]
        }
    })


@admin_bp_lots.route('/api/lots/<int:lot_id>', methods=['PUT'])
def update_lot(lot_id):
    data = request.json
    try:
        lot = ParkingLot.query.get_or_404(lot_id)
        new_count = data.get('number_of_spots')
        old_count = lot.number_of_spots
        print(f"Old count: {old_count}, New count: {new_count}")

        # Check for name conflict
        if ParkingLot.query.filter(
            ParkingLot.prime_location_name == data.get('prime_location_name'),
            ParkingLot.lot_id != lot_id
        ).first():
            return jsonify({'error': 'Lot name already exists'}), 409

        # Handle reduction
        if new_count < old_count:
            to_remove = old_count - new_count
            print(f"Attempting to remove {to_remove} spot(s)")

            # Get all available spots ordered by most recent
            available_spots = ParkingSpot.query.filter_by(
                lot_id=lot_id, status='A'
            ).order_by(ParkingSpot.spot_id.desc()).limit(to_remove).all()

            if len(available_spots) < to_remove:
                return jsonify({'error': f'Cannot reduce to {new_count}. Only {len(available_spots)} removable spots found.'}), 400

            for spot in available_spots:
                
                spot.status = 'X'

       
        elif new_count > old_count:
            to_add = new_count - old_count
            print(f"Adding {to_add} new spot(s)")
            for _ in range(to_add):
                db.session.add(ParkingSpot(lot_id=lot_id, status='A'))

        # Update lot info
        lot.prime_location_name = data.get('prime_location_name')
        lot.address = data.get('address')
        lot.pin_code = data.get('pin_code')
        lot.number_of_spots = new_count
        lot.price_per_hour = data.get('price_per_hour')

        db.session.commit()
        cache.delete("public_lots")

        return jsonify({'message': 'Lot updated successfully'}), 200

    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'Database error'}), 500
    except Exception as e:
        import traceback
        traceback.print_exc()
        db.session.rollback()
        return jsonify({'error': f'Failed to update lot: {str(e)}'}), 500



# Get total user count
@admin_bp_lots.route('/api/users/count')
def user_count():
    from backend.application.models import User
    return jsonify({'count': User.query.count()})

# Get total reservations
@admin_bp_lots.route('/api/reservations/count')
def reservation_count():
    from backend.application.models import Reservation
    return jsonify({'count': Reservation.query.count()})

# Get total parking lots
@admin_bp_lots.route('/api/lots/count')
def lot_count():
    from backend.application.models import ParkingLot
    return jsonify({'count': ParkingLot.query.count()})





