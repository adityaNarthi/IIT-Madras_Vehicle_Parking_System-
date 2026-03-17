from celery import Celery
from celery.schedules import crontab

# Create the Celery app
celery = Celery(
    'vehicle_parking_system',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)

# Force result backend and formats
celery.conf.update(
    result_backend='redis://localhost:6379/0',
    task_track_started=True,
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='Asia/Kolkata',        
    enable_utc=False                 
)


celery.conf.beat_schedule = {
    'send-daily-reminders': {
        'task': 'Celery.tasks.send_daily_reminders',
        'schedule': crontab(hour=15, minute=50),  # Every day at 11:00 AM
        'options': {'expires': 3600},
    },
    'send-monthly-reports': {
        'task': 'Celery.tasks.send_monthly_activity_reports',
        'schedule': crontab(hour=15, minute=52, day_of_month=28),  # 6 PM on 1st of the month
        'options': {'expires': 7200},
    },
}


celery.autodiscover_tasks(['Celery'])
