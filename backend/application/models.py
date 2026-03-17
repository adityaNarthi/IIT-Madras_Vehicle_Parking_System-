from .database import db
from datetime import datetime
from datetime import datetime
import pytz

india_tz = pytz.timezone("Asia/Kolkata")

class User(db.Model):
    __tablename__ = 'user'
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String, unique=True, nullable=False)
    password = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    phone_num = db.Column(db.String, nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    reservations = db.relationship('Reservation', backref='user', lazy=True)


class ParkingLot(db.Model):
    __tablename__ = 'parking_lot'
    lot_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    prime_location_name = db.Column(db.String, unique=True,nullable=False)
    address = db.Column(db.String, nullable=False)
    pin_code = db.Column(db.String, nullable=False)
    price_per_hour = db.Column(db.Float, nullable=False)
    number_of_spots = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(1), default='A')

    spots = db.relationship('ParkingSpot', backref='lot', cascade="all, delete-orphan", lazy=True)


class ParkingSpot(db.Model):
    __tablename__ = 'parking_spot'
    spot_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    lot_id = db.Column(db.Integer, db.ForeignKey('parking_lot.lot_id'), nullable=False)
    status = db.Column(db.String(1), nullable=False, default='A')  # A=Available, O=Occupied

    reservations = db.relationship('Reservation', backref='spot', lazy=True)


class Reservation(db.Model):
    __tablename__ = 'reservation'
    reservation_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.spot_id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)
    
    parking_timestamp = db.Column(db.DateTime,default=lambda: datetime.now(india_tz))
    leaving_timestamp = db.Column(db.DateTime, nullable=True)
    parking_cost = db.Column(db.Float, nullable=True)
    vehicle_number = db.Column(db.String, nullable=True)

    def calculate_cost(self, price_per_hour):
        if self.leaving_timestamp:
            # Ensure both timestamps are timezone-aware
            parking_time = self.parking_timestamp
            leaving_time = self.leaving_timestamp
            
            # If parking_timestamp is timezone-aware but leaving_timestamp is naive
            if parking_time.tzinfo is not None and leaving_time.tzinfo is None:
                leaving_time = india_tz.localize(leaving_time)
            
            # If leaving_timestamp is timezone-aware but parking_timestamp is naive
            elif parking_time.tzinfo is None and leaving_time.tzinfo is not None:
                parking_time = india_tz.localize(parking_time)
            
            # If both are naive, localize both to India timezone
            elif parking_time.tzinfo is None and leaving_time.tzinfo is None:
                parking_time = india_tz.localize(parking_time)
                leaving_time = india_tz.localize(leaving_time)
            
            duration = (leaving_time - parking_time).total_seconds() / 3600
            return max(round(duration * price_per_hour, 2), price_per_hour)
        return price_per_hour


class MonthlyReport(db.Model):
    __tablename__ = 'monthly_report'
    report_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.user_id'), nullable=False)
    month = db.Column(db.String, nullable=False) 
    total_bookings = db.Column(db.Integer, nullable=False)
    total_spent = db.Column(db.Float, nullable=False)
    most_used_lot = db.Column(db.String, nullable=True)

    generated_at = db.Column(db.DateTime, default=datetime.utcnow)
