from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.conf import settings
import os

from .forms import UserUpdateForm, ProfileUpdateForm
from .models import Profile


def get_user_profile(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile


@login_required
def profile(request):
    profile = get_user_profile(request.user)

    if request.method == "POST":
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile,
        )

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("profiles:profile")
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    context = {
        "u_form": u_form,
        "p_form": p_form,
    }

    return render(request, "profiles/profile.html", context)


profile_view = profile


@login_required
def remove_profile_image(request):
    profile = get_user_profile(request.user)
    
    if profile.profile_picture and profile.profile_picture.name:
        file_path = os.path.join(settings.MEDIA_ROOT, profile.profile_picture.name)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            os.remove(file_path)
        profile.profile_picture = None
        profile.save()
        messages.success(request, "Profile image has been removed.")
    
    return redirect("profiles:profile")