import os
from pathlib import Path
from django.conf import settings
from django.db import models
from django.contrib.auth.models import User
from django.templatetags.static import static


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    profile_picture = models.ImageField(
        upload_to="profile_pics/",
        default="profile_pics/default.png",
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.user.username

    @property
    def image_url(self):
        if self.profile_picture and self.profile_picture.name:
            file_path = Path(settings.MEDIA_ROOT) / self.profile_picture.name
            if file_path.exists():
                return self.profile_picture.url
        return static("images/default_avatar.svg")