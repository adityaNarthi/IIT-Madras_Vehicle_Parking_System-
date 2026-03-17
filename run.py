from flask import jsonify
from backend.application import create_app
from backend.application.database import db
from backend.application.models import User
from werkzeug.security import generate_password_hash
from Celery.tasks import send_daily_reminders

app = create_app()

@app.route("/test-celery")
def test_celery_route():
    result = send_daily_reminders.delay()
    return jsonify({"task_id": result.id}), 202


with app.app_context():
    db.create_all()
    admin = User.query.filter_by(username="admin").first()
    if not admin:
        admin = User(
            username="admin",
            password=generate_password_hash("admin123"),
            email="adi@gmail.com",
            phone_num="974523932379",
            is_admin=True
        )
        db.session.add(admin)
        db.session.commit()

if __name__ == "__main__":
    #app.run(debug=True)
    app.run(host='0.0.0.0', port=5000, debug=True)
