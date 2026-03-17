from flask import Blueprint, render_template, redirect, url_for, session,request,flash,jsonify
from backend.application.models import User,ParkingLot, ParkingSpot, Reservation
from backend.application.database import db
from datetime import datetime,date,timedelta
from flask_jwt_extended import jwt_required, get_jwt_identity
from sqlalchemy import func
from collections import defaultdict
from backend.application.extensions import cache
from celery.result import AsyncResult
from Celery.celery_app import celery 
from flask import current_app, send_from_directory, jsonify
import os


user_bp_download = Blueprint('userDownload', __name__, url_prefix='/user')

@user_bp_download.route('/api/export', methods=['POST'])
@jwt_required()
def start_export():
    from Celery.tasks import export_user_data  

    username = get_jwt_identity()
    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({"message": "Unauthorized"}), 403

    task = export_user_data.apply_async(args=[user.user_id])
    return jsonify({"task_id": task.id})



@user_bp_download.route('/api/export/status/<task_id>', methods=['GET'])
@jwt_required()
def check_export_status(task_id):
    result = AsyncResult(task_id, app=celery) 
    if result.ready():
        if result.successful():
            data = result.result
            if data.get('status') == 'SUCCESS':
                return jsonify({"status": "SUCCESS", "filename": data.get('filename')})
            else:
                return jsonify({"status": "FAILURE", "error": data.get('error')})
        else:
            return jsonify({"status": "FAILURE", "error": str(result.result)})
    return jsonify({"status": "PENDING"})

import os
from flask import current_app, send_file, abort

@user_bp_download.route('/api/export/download/<filename>', methods=['GET'])
def download_export(filename):
    from flask import send_file
    import os

    EXPORT_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'exports'))
    file_path = os.path.join(EXPORT_FOLDER, filename)

    if not os.path.exists(file_path):
        return {"message": "Export file not found"}, 404

    return send_file(file_path, as_attachment=True)
