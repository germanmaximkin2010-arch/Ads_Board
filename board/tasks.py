from celery import shared_task
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils import timezone
from datetime import timedelta

from board.models import Post
from users.models import User


@shared_task
def board_weely():
    today = timezone.now()
    last_week = today - timedelta(days=7)
    posts = Post.objects.filter(created_at__gte=last_week)
    for user in User.objects.all():
        html_content = render_to_string(
            template_name='board/board_weely.html',
            context={
                'posts': posts,
                'link': settings.SITE_URL,
                'user': user,
            }
        )

        msg = EmailMultiAlternatives(
            subject='Еженедельная рассылка объявлений!',
            body='',
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[user.email],
        )
        msg.attach_alternative(html_content, "text/html")
        msg.send()
