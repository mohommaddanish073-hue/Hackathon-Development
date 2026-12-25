"""Forms for CLARUS authentication and profile management."""

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction

from .models import UserProfile

User = get_user_model()


class SignupForm(forms.Form):
    """Validates new account registration and creates User + UserProfile."""

    full_name = forms.CharField(
        max_length=120,
        required=True,
        error_messages={"required": "Please enter your full name."},
    )
    email = forms.EmailField(
        max_length=254,
        required=True,
        error_messages={
            "required": "Please enter your email address.",
            "invalid": "Please enter a valid email address.",
        },
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        error_messages={"required": "Please create a password."},
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        error_messages={"required": "Please confirm your password."},
    )
    role = forms.ChoiceField(
        choices=UserProfile.Role.choices,
        required=True,
        error_messages={
            "required": "Please select whether you are joining as a Client or Freelancer.",
            "invalid_choice": "Please choose a valid role.",
        },
    )
    terms = forms.BooleanField(
        required=True,
        error_messages={"required": "Tick the box to agree to the Terms and Privacy Policy."},
    )

    def clean_full_name(self) -> str:
        name = " ".join(self.cleaned_data["full_name"].split())
        if len(name) < 2:
            raise ValidationError("Full name must be at least 2 characters long.")
        return name

    def clean_email(self) -> str:
        email = self.cleaned_data["email"].strip().lower()
        if (
            User.objects.filter(email__iexact=email).exists()
            or User.objects.filter(username__iexact=email).exists()
        ):
            raise ValidationError(
                "An account with this email address already exists. Please log in instead."
            )
        return email

    def clean_password1(self) -> str:
        password = self.cleaned_data.get("password1", "")
        # Run all AUTH_PASSWORD_VALIDATORS configured in settings.py.
        validate_password(password)
        return password

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            self.add_error("password2", "Passwords do not match. Please re-enter them.")
        return cleaned_data

    def save(self):
        """Create a new User with a hashed password and a linked UserProfile."""
        full_name = self.cleaned_data["full_name"]
        email = self.cleaned_data["email"]
        password = self.cleaned_data["password1"]
        role = self.cleaned_data["role"]

        # transaction.atomic ensures both User and UserProfile are saved together,
        # or neither is saved if an unexpected database error happens.
        with transaction.atomic():
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=full_name[:150],
            )
            UserProfile.objects.create(
                user=user,
                full_name=full_name,
                role=role,
            )
        return user


class LoginForm(forms.Form):
    """Validates email + password login fields and Remember Me option."""

    email = forms.EmailField(
        max_length=254,
        required=True,
        error_messages={
            "required": "Please enter your email address.",
            "invalid": "Please enter a valid email address.",
        },
    )
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        error_messages={"required": "Please enter your password."},
    )
    remember_me = forms.BooleanField(required=False)

    def clean_email(self) -> str:
        return self.cleaned_data["email"].strip().lower()


class ProfileUpdateForm(forms.ModelForm):
    """Allows a signed-in user to update basic profile information."""

    class Meta:
        model = UserProfile
        fields = ("full_name", "role")
        error_messages = {
            "full_name": {"required": "Please enter your full name."},
            "role": {"required": "Please select a role."},
        }

    def clean_full_name(self) -> str:
        name = " ".join(self.cleaned_data["full_name"].split())
        if len(name) < 2:
            raise ValidationError("Full name must be at least 2 characters long.")
        return name

    def save(self, commit: bool = True) -> UserProfile:
        profile = super().save(commit=False)
        if commit:
            with transaction.atomic():
                profile.save()
                # Keep Django's User.first_name in sync with profile.full_name.
                profile.user.first_name = profile.full_name[:150]
                profile.user.save(update_fields=["first_name"])
        return profile

