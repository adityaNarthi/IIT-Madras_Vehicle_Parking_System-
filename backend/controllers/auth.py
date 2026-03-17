from flask import Flask, render_template, request,redirect,url_for,session,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask import current_app as app
from backend.application.models import User
from backend.application.database import db
from datetime import datetime
from flask import Blueprint
from werkzeug.security import check_password_hash,generate_password_hash
from flask_jwt_extended import JWTManager, create_access_token
from flask import Blueprint, jsonify
from backend.application.models  import User, Reservation, ParkingLot 


auth_bp = Blueprint('auth', __name__)


@auth_bp.route("/api/login", methods=["POST"])
def api_login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=username).first()

    if user and check_password_hash(user.password, password):
        
        access_token = create_access_token(identity=username)
        return jsonify({
            "message": "Login successful",
            "token": access_token,
            "is_admin": bool(user.is_admin)
        }), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401

@auth_bp.route("/api/register", methods=["POST"])
def api_register():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")
    phone_num = data.get("phone_num")

    if User.query.filter_by(username=username).first():
        return jsonify({"message": "Username already exists"}), 400

    new_user = User(
        username=username,
        password=generate_password_hash(password),
        email=email,
        phone_num=phone_num,
        is_admin=False
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Registration successful"}), 200



@auth_bp.route('/api/stats', methods=['GET'])
def get_stats():
    try:
        total_users = db.session.query(User).count()
        total_bookings = db.session.query(Reservation).count()
        total_lots = db.session.query(ParkingLot).count()

        return jsonify({
            'users': total_users,
            'bookings': total_bookings,
            'lots': total_lots
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500