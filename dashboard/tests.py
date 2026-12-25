"""Automated tests for Phase 6 User Dashboard."""

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile

User = get_user_model()


class DashboardPhase6Tests(TestCase):
    def setUp(self):
        self.login_url = reverse("accounts:login")
        self.overview_url = reverse("dashboard:home")
        self.projects_url = reverse("dashboard:projects")
        self.analysis_url = reverse("dashboard:analysis")
        self.questions_url = reverse("dashboard:questions")
        self.profile_url = reverse("dashboard:profile")
        self.settings_url = reverse("dashboard:settings")
        self.all_urls = [
            self.overview_url,
            self.projects_url,
            self.analysis_url,
            self.questions_url,
            self.profile_url,
            self.settings_url,
        ]
        self.password = "Clarus!StrongPass92"

    def _create_user(self, email="danish@example.com", full_name="Danish Khan", role="client"):
        user = User.objects.create_user(
            username=email,
            email=email,
            password=self.password,
            first_name=full_name,
        )
        UserProfile.objects.create(user=user, full_name=full_name, role=role)
        return user

    def test_all_dashboard_routes_require_login(self):
        for url in self.all_urls:
            resp = self.client.get(url)
            self.assertRedirects(resp, f"{self.login_url}?next={url}")

    def test_client_dashboard_overview_and_real_zero_stats(self):
        user = self._create_user(email="client@example.com", full_name="Danish Khan", role="client")
        self.client.force_login(user)

        resp = self.client.get(self.overview_url)
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Welcome back, Danish!")
        self.assertContains(resp, "Clarify Your Project Idea")
        self.assertContains(resp, "No projects yet")
        self.assertContains(resp, "No activity yet")
        self.assertEqual(resp.context["stats"]["total_projects"], 0)
        self.assertEqual(resp.context["stats"]["total_analyses"], 0)
        self.assertEqual(resp.context["stats"]["completed_projects"], 0)
        self.assertEqual(resp.context["stats"]["attention_projects"], 0)

    def test_freelancer_dashboard_shows_freelancer_content(self):
        user = self._create_user(
            email="freelancer@example.com", full_name="Meera Shah", role="freelancer"
        )
        self.client.force_login(user)

        resp = self.client.get(self.overview_url)
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Welcome back, Meera!")
        self.assertContains(resp, "Analyse Client Requirements")
        self.assertContains(resp, "Client Requirements Workspace")

    def test_user_without_profile_gets_safe_default_profile(self):
        user = User.objects.create_user(
            username="noprofile@example.com",
            email="noprofile@example.com",
            password=self.password,
        )
        self.client.force_login(user)

        resp = self.client.get(self.overview_url)
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(UserProfile.objects.filter(user=user).exists())
        self.assertContains(resp, "noprofile@example.com")

    def test_all_subpages_render_for_authenticated_user(self):
        user = self._create_user()
        self.client.force_login(user)

        for url in self.all_urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed rendering {url}")

        self.assertContains(self.client.get(self.projects_url), "No projects to show yet")
        self.assertContains(self.client.get(self.analysis_url), "How analysis works")
        self.assertContains(self.client.get(self.questions_url), "No clarification questions yet")
        self.assertContains(self.client.get(self.settings_url), "Reset Password")

    def test_dashboard_profile_updates_only_logged_in_user(self):
        user_a = self._create_user(email="a@example.com", full_name="User A", role="client")
        user_b = self._create_user(email="b@example.com", full_name="User B", role="freelancer")

        self.client.force_login(user_a)
        resp = self.client.post(
            self.profile_url,
            {"full_name": "Updated User A", "role": "freelancer"},
            follow=True,
        )
        self.assertRedirects(resp, self.profile_url)
        self.assertContains(resp, "updated successfully")
        user_a.profile.refresh_from_db()
        user_b.profile.refresh_from_db()
        self.assertEqual(user_a.profile.full_name, "Updated User A")
        self.assertEqual(user_a.profile.role, UserProfile.Role.FREELANCER)
        self.assertEqual(user_b.profile.full_name, "User B")
