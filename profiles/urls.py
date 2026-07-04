from django.urls import path
from . import views

app_name = "profiles"

urlpatterns = [
    path("", views.profile_view, name="profile"),
    path("remove-image/", views.remove_profile_image, name="remove_image"),
]