import os
from flask import Flask, jsonify
from backend.application.config import LocalDevelopmentConfig
from backend.application.database import db
from backend.controllers.init import register_blueprints
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta

def create_app():
    app = Flask(__name__, template_folder="templates")

    if os.getenv('ENV', "development") == "production":
        raise Exception("Currently, no production config is set up")
    else:
        print("Starting local development")
        app.config.from_object(LocalDevelopmentConfig())

    db.init_app(app)
    app.app_context().push()
    register_blueprints(app)

    # Initialize extensions
    CORS(app, supports_credentials=True)
    app.secret_key = '123'
    app.config['JWT_SECRET_KEY'] = 'super-secret-key'
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
    app.config['JWT_CSRF_CHECK_FORM'] = False
    app.config['JWT_CSRF_IN_COOKIES'] = False

    jwt = JWTManager(app)

    from backend.application.extensions import cache

    cache.init_app(app, config={
        'CACHE_TYPE': 'RedisCache',
        'CACHE_REDIS_HOST': 'localhost',
        'CACHE_REDIS_PORT': 6379,
        'CACHE_DEFAULT_TIMEOUT': 300  # Default TTL = 5 mins
    })





    # JWT error handlers
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({"message": "Token has expired"}), 401

    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({"message": "Invalid token"}), 401

    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({"message": "Authorization token is required"}), 401

    @jwt.needs_fresh_token_loader
    def token_not_fresh_callback(jwt_header, jwt_payload):
        return jsonify({"message": "Fresh token required"}), 401

    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return jsonify({"message": "Token has been revoked"}), 401

    return app
