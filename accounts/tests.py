"""Automated tests for Phase 5 authentication, profile, and security checks."""

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase
from django.urls import reverse

from .models import UserProfile

User = get_user_model()


class AuthenticationPhase5Tests(TestCase):
    def setUp(self):
        self.signup_url = reverse("accounts:signup")
        self.login_url = reverse("accounts:login")
        self.logout_url = reverse("accounts:logout")
        self.profile_url = reverse("accounts:profile")
        self.dashboard_url = reverse("dashboard:home")
        self.home_url = reverse("home")
        self.reset_url = reverse("accounts:password_reset")
        self.strong_password = "Clarus!StrongPass92"

    def _create_user(self, email="user@example.com", password=None, role="client", is_active=True):
        user = User.objects.create_user(
            username=email.lower(),
            email=email.lower(),
            password=password or self.strong_password,
            first_name="Test User",
            is_active=is_active,
        )
        UserProfile.objects.create(user=user, full_name="Test User", role=role)
        return user

    # --- Signup ---
    def test_signup_creates_user_with_hashed_password_and_role(self):
        response = self.client.post(
            self.signup_url,
            {
                "full_name": "Aarav Patel",
                "email": "Aarav@Example.com",
                "password1": self.strong_password,
                "password2": self.strong_password,
                "role": "freelancer",
                "terms": "on",
            },
        )
        self.assertRedirects(response, self.login_url)
        user = User.objects.get(email="aarav@example.com")
        self.assertNotEqual(user.password, self.strong_password)
        self.assertTrue(user.check_password(self.strong_password))
        self.assertEqual(user.profile.role, UserProfile.Role.FREELANCER)
        self.assertEqual(user.profile.full_name, "Aarav Patel")
        # Must not auto-login on signup.
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_signup_preselects_role_from_query_string(self):
        response = self.client.get(f"{self.signup_url}?role=freelancer")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["selected_role"], "freelancer")

    def test_signup_rejects_duplicate_email_case_insensitive(self):
        self._create_user(email="duplicate@example.com")
        response = self.client.post(
            self.signup_url,
            {
                "full_name": "Second User",
                "email": "DUPLICATE@example.com",
                "password1": self.strong_password,
                "password2": self.strong_password,
                "role": "client",
                "terms": "on",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")
        self.assertEqual(User.objects.filter(email__iexact="duplicate@example.com").count(), 1)

    def test_signup_rejects_invalid_email(self):
        response = self.client.post(
            self.signup_url,
            {
                "full_name": "Test",
                "email": "not-an-email",
                "password1": self.strong_password,
                "password2": self.strong_password,
                "role": "client",
                "terms": "on",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "valid email address")

    def test_signup_rejects_password_mismatch(self):
        response = self.client.post(
            self.signup_url,
            {
                "full_name": "Test User",
                "email": "mismatch@example.com",
                "password1": self.strong_password,
                "password2": "DifferentPass!99",
                "role": "client",
                "terms": "on",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Passwords do not match")

    def test_signup_rejects_weak_password(self):
        response = self.client.post(
            self.signup_url,
            {
                "full_name": "Test User",
                "email": "weak@example.com",
                "password1": "123456",
                "password2": "123456",
                "role": "client",
                "terms": "on",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(email="weak@example.com").exists())

    # --- Login ---
    def test_valid_login_creates_session_and_redirects_to_dashboard(self):
        self._create_user(email="login@example.com")
        response = self.client.post(
            self.login_url,
            {
                "email": "LOGIN@example.com",
                "password": self.strong_password,
            },
        )
        self.assertRedirects(response, self.dashboard_url)
        self.assertIn("_auth_user_id", self.client.session)
        # Remember me unchecked -> expire session when browser closes.
        self.assertTrue(self.client.session.get_expire_at_browser_close())

    def test_remember_me_sets_persistent_session(self):
        self._create_user(email="remember@example.com")
        response = self.client.post(
            self.login_url,
            {
                "email": "remember@example.com",
                "password": self.strong_password,
                "remember_me": "on",
            },
        )
        self.assertRedirects(response, self.dashboard_url)
        self.assertFalse(self.client.session.get_expire_at_browser_close())

    def test_invalid_login_shows_generic_error(self):
        self._create_user(email="wrong@example.com")
        response = self.client.post(
            self.login_url,
            {"email": "wrong@example.com", "password": "WrongPassword!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Invalid email address or password.")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_inactive_user_cannot_login(self):
        self._create_user(email="inactive@example.com", is_active=False)
        response = self.client.post(
            self.login_url,
            {"email": "inactive@example.com", "password": self.strong_password},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "inactive")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_authenticated_user_redirected_from_login_and_signup(self):
        user = self._create_user(email="already@example.com")
        self.client.force_login(user)
        self.assertRedirects(self.client.get(self.login_url), self.dashboard_url)
        self.assertRedirects(self.client.get(self.signup_url), self.dashboard_url)

    # --- Logout ---
    def test_logout_rejects_get_and_allows_post(self):
        user = self._create_user(email="logout@example.com")
        self.client.force_login(user)

        # GET must not log the user out (405 Method Not Allowed).
        get_resp = self.client.get(self.logout_url)
        self.assertEqual(get_resp.status_code, 405)
        self.assertIn("_auth_user_id", self.client.session)

        # POST clears the session and redirects to landing page.
        post_resp = self.client.post(self.logout_url, follow=True)
        self.assertRedirects(post_resp, self.home_url)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertContains(post_resp, "logged out successfully")

    # --- Protected routes & safe redirects ---
    def test_protected_routes_require_login_and_preserve_next(self):
        resp = self.client.get(self.dashboard_url)
        self.assertRedirects(resp, f"{self.login_url}?next={self.dashboard_url}")

        prof_resp = self.client.get(self.profile_url)
        self.assertRedirects(prof_resp, f"{self.login_url}?next={self.profile_url}")

    def test_login_redirects_to_safe_next_and_blocks_external_next(self):
        self._create_user(email="next@example.com")
        # Safe internal redirect
        safe_resp = self.client.post(
            self.login_url,
            {
                "email": "next@example.com",
                "password": self.strong_password,
                "next": self.profile_url,
            },
        )
        self.assertRedirects(safe_resp, self.profile_url)
        self.client.logout()

        # Unsafe external redirect must fall back to dashboard
        unsafe_resp = self.client.post(
            self.login_url,
            {
                "email": "next@example.com",
                "password": self.strong_password,
                "next": "https://evil.example.com/phish",
            },
        )
        self.assertRedirects(unsafe_resp, self.dashboard_url)

    # --- Profile ---
    def test_profile_displays_and_updates_only_current_user(self):
        user_a = self._create_user(email="usera@example.com", role="client")
        user_b = self._create_user(email="userb@example.com", role="freelancer")

        self.client.force_login(user_a)
        get_resp = self.client.get(self.profile_url)
        self.assertEqual(get_resp.status_code, 200)
        self.assertContains(get_resp, "usera@example.com")
        self.assertNotContains(get_resp, "userb@example.com")

        post_resp = self.client.post(
            self.profile_url,
            {"full_name": "Updated Name", "role": "freelancer"},
            follow=True,
        )
        self.assertRedirects(post_resp, self.profile_url)
        user_a.profile.refresh_from_db()
        user_b.profile.refresh_from_db()
        self.assertEqual(user_a.profile.full_name, "Updated Name")
        self.assertEqual(user_a.profile.role, UserProfile.Role.FREELANCER)
        self.assertEqual(user_b.profile.full_name, "Test User")

    # --- Password Reset ---
    def test_password_reset_flow(self):
        user = self._create_user(email="reset@example.com")
        resp = self.client.post(self.reset_url, {"email": "reset@example.com"})
        self.assertRedirects(resp, reverse("accounts:password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("/accounts/reset/", mail.outbox[0].body)

        # Extract the confirmation path from the email body.
        reset_link = [line.strip() for line in mail.outbox[0].body.splitlines() if "/accounts/reset/" in line][0]
        confirm_path = reset_link.split("testserver")[-1]
        confirm_get = self.client.get(confirm_path, follow=True)
        self.assertEqual(confirm_get.status_code, 200)
        self.assertContains(confirm_get, "Set a new password")

        new_password = "NewClarus!Password88"
        confirm_post = self.client.post(
            confirm_get.request["PATH_INFO"],
            {"new_password1": new_password, "new_password2": new_password},
        )
        self.assertRedirects(confirm_post, reverse("accounts:password_reset_complete"))

        user.refresh_from_db()
        self.assertTrue(user.check_password(new_password))

    # --- Landing Page & Navbar ---
    def test_landing_page_works_for_visitors_and_authenticated_users(self):
        visitor_resp = self.client.get(self.home_url)
        self.assertEqual(visitor_resp.status_code, 200)
        self.assertContains(visitor_resp, reverse("accounts:login"))
        self.assertContains(visitor_resp, reverse("accounts:signup"))

        user = self._create_user(email="nav@example.com")
        self.client.force_login(user)
        auth_resp = self.client.get(self.home_url)
        self.assertEqual(auth_resp.status_code, 200)
        self.assertContains(auth_resp, reverse("dashboard:home"))
        self.assertContains(auth_resp, reverse("accounts:profile"))
        self.assertContains(auth_resp, reverse("accounts:logout"))
