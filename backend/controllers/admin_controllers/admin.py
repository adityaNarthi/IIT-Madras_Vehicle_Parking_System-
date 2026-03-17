from flask import Blueprint, render_template, redirect, url_for, session,jsonify
from backend.application.models import User
from backend.application.database import db

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Get all users
@admin_bp.route('/api/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([
        {
            'user_id': u.user_id,
            'username': u.username,
            'email': u.email,
            'phone_num': u.phone_num,
            'is_admin': u.is_admin
        }
        for u in users
    ])

# Delete a user
@admin_bp.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'User deleted successfully'})