# Celery/flask_app_wrapper.py

from backend.application import create_app

def get_app_context():
    app = create_app()
    return app.app_context()
