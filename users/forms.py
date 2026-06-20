import secrets
from allauth.account.forms import SignupForm
from django.conf import settings
from django.core.mail import send_mail


class UsersSignupForm(SignupForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = ''
        self.fields['email'].label = ''
        self.fields['password1'].label = ''
        self.fields['password2'].label = ''
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''

    def save(self, request):
        user = super().save(request)
        user.is_active = False
        user_code = secrets.token_urlsafe(7)
        user.code = user_code
        user.save()

        send_mail(
            subject='Активируйте ваш аккаунт!',
            message=f'Активируйте новый аккаунт с помощью кода: {user_code}',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
        )

        return user
