from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Profile


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "email"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({
                "class": "form-control",
                "placeholder": field.label,
            })


class ProfileUpdateForm(forms.ModelForm):
    profile_picture = forms.ImageField(
        required=False,
        widget=forms.FileInput(attrs={
            "class": "form-control",
            "accept": "image/*",
        }),
        label="Profile Image",
    )

    class Meta:
        model = Profile
        fields = ["profile_picture"]

    def clean_profile_picture(self):
        picture = self.cleaned_data.get("profile_picture")

        if picture:
            valid_types = [
                "image/jpeg",
                "image/png",
                "image/gif",
                "image/webp",
            ]
            max_size = 5 * 1024 * 1024

            if picture.content_type not in valid_types:
                raise ValidationError("Upload a JPEG, PNG, GIF, or WEBP image.")

            if picture.size > max_size:
                raise ValidationError("Image file too large. Maximum size is 5MB.")

        return picture