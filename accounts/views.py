"""Views for CLARUS authentication and user profile management."""

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import LoginForm, ProfileUpdateForm, SignupForm
from .models import UserProfile

User = get_user_model()


def _get_safe_redirect_url(request, candidate: str) -> str:
    """Return candidate URL only if it safely points to this same host."""
    if candidate and url_has_allowed_host_and_scheme(
        url=candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return reverse("dashboard:home")


def signup_view(request):
    """Handle user registration for Client and Freelancer accounts."""
    if request.user.is_authenticated:
        return redirect("dashboard:home")

    role_param = request.GET.get("role", "").strip().lower()
    valid_roles = {UserProfile.Role.CLIENT, UserProfile.Role.FREELANCER}
    initial_role = role_param if role_param in valid_roles else ""

    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your account has been created successfully. Please log in to continue.",
            )
            return redirect("accounts:login")
        selected_role = request.POST.get("role", "").strip().lower()
    else:
        form = SignupForm(initial={"role": initial_role} if initial_role else None)
        selected_role = initial_role

    return render(
        request,
        "accounts/signup.html",
        {
            "form": form,
            "selected_role": selected_role,
        },
    )


def login_view(request):
    """Authenticate a user using their email address and password."""
    if request.user.is_authenticated:
        return redirect("dashboard:home")

    next_url = request.POST.get("next") or request.GET.get("next") or ""

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            remember_me = form.cleaned_data["remember_me"]

            # Look up the user by email so accounts created with either username=email
            # or Django admin work safely, while still using Django's authenticate().
            matched_user = User.objects.filter(email__iexact=email).first()
            if matched_user and not matched_user.is_active:
                if matched_user.check_password(password):
                    form.add_error(
                        None,
                        "This account is inactive. Please contact support for assistance.",
                    )
                else:
                    form.add_error(None, "Invalid email address or password.")
            else:
                username_to_auth = matched_user.get_username() if matched_user else email
                user = authenticate(request, username=username_to_auth, password=password)
                if user is not None:
                    login(request, user)
                    # Remember me unchecked -> expire session when browser closes.
                    # Remember me checked -> use Django's default persistent session.
                    if not remember_me:
                        request.session.set_expiry(0)
                    messages.success(request, "You have logged in successfully.")
                    return redirect(_get_safe_redirect_url(request, next_url))

                form.add_error(None, "Invalid email address or password.")
    else:
        form = LoginForm()

    return render(
        request,
        "accounts/login.html",
        {
            "form": form,
            "next": next_url,
        },
    )


@require_POST
def logout_view(request):
    """Log out the current user via POST and redirect to the landing page."""
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("home")


@login_required
def profile_view(request):
    """Display and allow basic editing of the signed-in user's own profile."""
    profile, _ = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={
            "full_name": request.user.get_full_name() or request.user.email or request.user.username,
            "role": UserProfile.Role.CLIENT,
        },
    )

    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("accounts:profile")
    else:
        form = ProfileUpdateForm(instance=profile)

    return render(
        request,
        "accounts/profile.html",
        {
            "profile": profile,
            "form": form,
        },
    )




