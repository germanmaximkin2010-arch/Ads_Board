from django.urls import path
from .views import confirm_user
urlpatterns = [
    path('confirm/user/', confirm_user, name='confirm_user'),
]
