from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import UserProfile
from django.contrib.auth.models import User

@login_required
def profile(request):
    """Страница профиля текущего пользователя."""
    return render(request, 'accounts/profile.html', {'user': request.user})
@login_required
def edit_profile(request):
    profile = request.user.userprofile
    if request.method == 'POST':
        user = request.user
        user.email = request.POST.get('email', user.email)
        user.save()

        profile.bio = request.POST.get('bio', profile.bio)
        if 'avatar' in request.FILES:
            profile.avatar = request.FILES['avatar']
        profile.save()
        return redirect('profile')
    return render(request, 'accounts/edit_profile.html', {'profile': profile})

@login_required
def delete_profile(request):
    if request.method == 'POST':
        user = request.user
        logout(request)
        user.delete()
        return redirect('home')
    return render(request, 'accounts/delete_profile.html')