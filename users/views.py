from django.shortcuts import render, redirect

from users.models import User


def confirm_user(request):
    if 'code' in request.POST:
        code = request.POST['code']
        user = User.objects.filter(code=code)
        if user.exists():
            user.update(is_active=True)
            user.update(code=None)
            return redirect('account_login')
    return render(request, 'users/invalid_code.html')



