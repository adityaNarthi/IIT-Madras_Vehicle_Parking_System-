from datetime import timedelta
from celery.schedules import crontab

CELERYBEAT_SCHEDULE = {
    'send-daily-reminders': {
        'task': 'Celery.tasks.send_daily_reminders',
        'schedule':  crontab(hour=11, minute=0), # Once every day
        'options': {'expires': 20},
    },
    'send-monthly-reports': {
        'task': 'Celery.tasks.send_monthly_activity_reports',
        'schedule': crontab(hour=18, minute=0, day_of_month=1),    # 6 PM on the first of every month
        'options': {'expires': 7200},
    },
}


