"""Tests for Phase 7 Client Request Input (Test Group A)."""

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile

from .forms import MAX_REQUEST_LENGTH
from .models import ClientRequest, Project

User = get_user_model()


class ClientRequestInputPhase7Tests(TestCase):
    def setUp(self):
        self.password = "Clarus!StrongPass92"
        self.user = self._create_user("owner@example.com", "Owner User")
        self.other_user = self._create_user("other@example.com", "Other User")
        self.create_url = reverse("projects:create")

    def _create_user(self, email, full_name):
        user = User.objects.create_user(username=email, email=email, password=self.password)
        UserProfile.objects.create(user=user, full_name=full_name, role=UserProfile.Role.CLIENT)
        return user

    def test_unauthenticated_submission_redirects_to_login(self):
        resp = self.client.get(self.create_url)
        self.assertRedirects(resp, f"{reverse('accounts:login')}?next={self.create_url}")

    def test_empty_and_whitespace_request_rejected(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            self.create_url,
            {"project_name": "My App", "original_text": "     \n\t   "},
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Project.objects.count(), 0)
        self.assertContains(resp, "cannot be empty")

    def test_very_short_request_rejected(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            self.create_url,
            {"project_name": "Short", "original_text": "Build site"},
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Project.objects.count(), 0)
        self.assertContains(resp, "at least 20 characters")

    def test_oversized_request_rejected(self):
        self.client.force_login(self.user)
        resp = self.client.post(
            self.create_url,
            {
                "project_name": "Too Long",
                "original_text": "A" * (MAX_REQUEST_LENGTH + 5),
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Project.objects.count(), 0)
        self.assertContains(resp, f"cannot exceed {MAX_REQUEST_LENGTH}")

    def test_normal_request_saved_verbatim_and_linked_to_user(self):
        self.client.force_login(self.user)
        raw_message = (
            "Build a modern e-commerce website for my clothing business with payment options.\n"
            "Complete it ASAP."
        )
        context_note = "Client mentioned budget will be shared next Monday."
        resp = self.client.post(
            self.create_url,
            {
                "project_name": "Clothing Store",
                "project_category": Project.Category.ECOMMERCE,
                "source_type": ClientRequest.SourceType.WHATSAPP,
                "original_text": raw_message,
                "additional_context": context_note,
                "action": "submit",
            },
        )
        project = Project.objects.get(user=self.user, project_name="Clothing Store")
        self.assertRedirects(resp, reverse("projects:detail", kwargs={"pk": project.pk}))
        self.assertEqual(project.status, Project.Status.SUBMITTED)
        self.assertEqual(project.client_request.original_text, raw_message)
        self.assertEqual(project.client_request.additional_context, context_note)
        self.assertEqual(project.client_request.source_type, ClientRequest.SourceType.WHATSAPP)

    def test_save_draft_sets_draft_status(self):
        self.client.force_login(self.user)
        self.client.post(
            self.create_url,
            {
                "project_name": "Draft Project",
                "original_text": "Need a portfolio site with a contact form and project showcase.",
                "action": "draft",
            },
        )
        project = Project.objects.get(project_name="Draft Project")
        self.assertEqual(project.status, Project.Status.DRAFT)

    def test_special_unicode_and_malicious_html_are_escaped(self):
        self.client.force_login(self.user)
        payload = "Build café site — ₹50,000 budget <script>alert('xss')</script> ASAP!"
        self.client.post(
            self.create_url,
            {
                "project_name": "Unicode & XSS Test",
                "original_text": payload,
                "action": "submit",
            },
        )
        project = Project.objects.get(project_name="Unicode & XSS Test")
        self.assertEqual(project.client_request.original_text, payload)

        detail_resp = self.client.get(reverse("projects:detail", kwargs={"pk": project.pk}))
        self.assertEqual(detail_resp.status_code, 200)
        self.assertNotContains(detail_resp, "<script>alert('xss')</script>")
        self.assertContains(detail_resp, "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;")

    def test_duplicate_project_names_allowed(self):
        self.client.force_login(self.user)
        for _ in range(2):
            self.client.post(
                self.create_url,
                {
                    "project_name": "Client Website",
                    "original_text": "Need a responsive website for my local bakery with online menu.",
                    "action": "submit",
                },
            )
        self.assertEqual(Project.objects.filter(user=self.user, project_name="Client Website").count(), 2)

    def test_other_user_cannot_access_project_detail(self):
        project = Project.objects.create(user=self.user, project_name="Private Project")
        ClientRequest.objects.create(
            project=project,
            original_text="Confidential client requirements for an internal billing tool.",
        )

        self.client.force_login(self.other_user)
        resp = self.client.get(reverse("projects:detail", kwargs={"pk": project.pk}))
        self.assertEqual(resp.status_code, 404)

    def test_dashboard_reflects_real_saved_projects(self):
        self.client.force_login(self.user)
        project = Project.objects.create(
            user=self.user,
            project_name="Real Saved Project",
            status=Project.Status.SUBMITTED,
        )
        ClientRequest.objects.create(
            project=project,
            original_text="Build a college management portal with attendance tracking.",
        )
        overview = self.client.get(reverse("dashboard:home"))
        self.assertEqual(overview.context["stats"]["total_projects"], 1)
        self.assertContains(overview, "Real Saved Project")

        projects_page = self.client.get(reverse("dashboard:projects"))
        self.assertContains(projects_page, "Real Saved Project")
