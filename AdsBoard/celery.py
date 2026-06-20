import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AdsBoard.settings')

app = Celery('Notifications')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

app.conf.beat_schedule = {
    'weekly_board': {
        'task': 'board.tasks.board_weely',
        'schedule': 10,
    }
}