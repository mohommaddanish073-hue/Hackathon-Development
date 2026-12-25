"""Automated tests for Phases 8, 9, and 10 (Text Processing, Extraction, Ambiguity)."""

from datetime import datetime
import json
from unittest.mock import patch
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile
from projects.models import ClientRequest, Project

from .models import Analysis, ExtractedRequirement
from .services.ambiguity_detector import detect_ambiguities
from .services.evidence_validator import verify_evidence
from .services.pipeline import run_analysis_pipeline
from .services.requirement_extractor import extract_requirements
from .services.text_processor import process_client_text

User = get_user_model()

SAMPLE_ECOMMERCE_REQUEST = (
    "Build a modern e-commerce website for my clothing business with payment options. "
    "It should be fast and user-friendly. Complete it ASAP."
)


class TextProcessingPhase8Tests(TestCase):
    def test_preserves_original_text_and_segments_sentences_with_offsets(self):
        raw = "Build a website for my clothing brand.   It should support online payments.\nComplete it ASAP."
        result = process_client_text(raw)
        self.assertEqual(result["processing_status"], "completed")
        self.assertEqual(result["original_text"], raw)
        self.assertGreaterEqual(len(result["sentences"]), 2)
        for sent in result["sentences"]:
            self.assertEqual(raw[sent["start"] : sent["end"]], sent["text"])

    def test_detects_explicit_relative_and_vague_dates_without_inventing(self):
        ref = datetime(2026, 12, 25, 10, 0, tzinfo=ZoneInfo("Asia/Kolkata"))
        text = "Finish phase 1 by January 10, 2027. Deliver demo within 10 days. Launch ASAP."
        result = process_client_text(text, reference_dt=ref)
        types = {d["original_text"].lower(): d for d in result["date_expressions"]}

        self.assertIn("january 10, 2027", types)
        self.assertEqual(types["january 10, 2027"]["expression_type"], "explicit")

        self.assertIn("within 10 days", types)
        self.assertEqual(types["within 10 days"]["expression_type"], "relative")
        self.assertEqual(types["within 10 days"]["resolved_date"], "2027-01-04")

        self.assertIn("asap", types)
        self.assertEqual(types["asap"]["expression_type"], "vague")
        self.assertIsNone(types["asap"]["resolved_date"])

    def test_detects_currency_and_technical_phrases(self):
        text = "Budget is ₹50,000. Build using Python and Django with login and admin panel."
        result = process_client_text(text)
        money = [e for e in result["entities"] if e["label"] == "MONEY"]
        self.assertTrue(any("50,000" in e["text"] for e in money))
        phrase_texts = [p["text"].lower() for p in result["important_phrases"]]
        self.assertIn("python", phrase_texts)
        self.assertIn("django", phrase_texts)

    def test_handles_empty_whitespace_and_bullet_points(self):
        self.assertEqual(process_client_text("")["processing_status"], "failed")
        self.assertEqual(process_client_text("   \n\t ")["processing_status"], "failed")

        bullets = "Features needed:\n- Login\n- Dashboard\n- PDF export"
        res = process_client_text(bullets)
        self.assertEqual(res["processing_status"], "completed")
        self.assertGreaterEqual(len(res["tokens"]), 6)


class EvidenceValidatorAndExtractionPhase9Tests(TestCase):
    def test_evidence_validator_exact_approximate_and_not_found(self):
        text = "Build a modern e-commerce website with payment options."
        exact = verify_evidence(text, "e-commerce website")
        self.assertEqual(exact["validation_status"], "exact")
        self.assertEqual(text[exact["start"] : exact["end"]], "e-commerce website")

        approx = verify_evidence(text, "PAYMENT   OPTIONS")
        self.assertEqual(approx["validation_status"], "approximate")

        fake = verify_evidence(text, "blockchain NFT marketplace")
        self.assertEqual(fake["validation_status"], "not_found")
        self.assertIsNone(fake["start"])

    @patch("analyzer.services.requirement_extractor.generate_json")
    def test_extract_requirements_validates_pydantic_and_evidence(self, mock_gen):
        mock_payload = {
            "project_info": {
                "project_type": "E-commerce website",
                "business_domain": "Clothing business",
                "evidence": "e-commerce website",
            },
            "functional_requirements": [
                {
                    "name": "E-commerce website",
                    "category": "Functional",
                    "description": "Online store for clothing",
                    "evidence": "e-commerce website",
                    "is_inferred": False,
                },
                {
                    "name": "Payment functionality",
                    "category": "Functional",
                    "description": "Support payment options",
                    "evidence": "payment options",
                    "is_inferred": False,
                },
                {
                    "name": "Hallucinated feature",
                    "category": "Functional",
                    "description": "AI chatbot",
                    "evidence": "24/7 AI chatbot",
                    "is_inferred": False,
                },
            ],
            "non_functional_requirements": [
                {
                    "name": "Modern design",
                    "category": "Design",
                    "description": "Modern appearance",
                    "evidence": "modern",
                    "is_inferred": False,
                },
                {
                    "name": "Fast website",
                    "category": "Non-Functional",
                    "description": "Fast performance",
                    "evidence": "fast",
                    "is_inferred": False,
                },
                {
                    "name": "User-friendly experience",
                    "category": "Non-Functional",
                    "description": "User-friendly",
                    "evidence": "user-friendly",
                    "is_inferred": False,
                },
            ],
            "constraints": [
                {
                    "constraint_type": "deadline",
                    "value": "ASAP",
                    "evidence": "ASAP",
                }
            ],
            "deliverables": [],
            "date_expressions": [],
        }
        mock_gen.return_value = (json.dumps(mock_payload), "gemini-2.5-flash")

        result = extract_requirements(SAMPLE_ECOMMERCE_REQUEST)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["validation_status"], "valid")
        reqs = result["data"]["functional_requirements"]
        self.assertEqual(reqs[0]["evidence_ref"]["validation_status"], "exact")
        self.assertEqual(reqs[2]["evidence_ref"]["validation_status"], "not_found")

    @patch.dict("os.environ", {"GEMINI_API_KEY": ""}, clear=False)
    def test_missing_api_key_fails_gracefully_without_faking_success(self):
        result = extract_requirements(SAMPLE_ECOMMERCE_REQUEST)
        self.assertEqual(result["status"], "failed")
        self.assertIn("GEMINI_API_KEY", result["error"])


class AmbiguityAndPipelinePhase10Tests(TestCase):
    def setUp(self):
        self.password = "Clarus!StrongPass92"
        self.user = User.objects.create_user(
            username="u@example.com", email="u@example.com", password=self.password
        )
        UserProfile.objects.create(user=self.user, full_name="Owner", role=UserProfile.Role.CLIENT)
        self.other = User.objects.create_user(
            username="o@example.com", email="o@example.com", password=self.password
        )
        UserProfile.objects.create(user=self.other, full_name="Other", role=UserProfile.Role.CLIENT)

    def test_sample_ecommerce_ambiguity_detection(self):
        extraction_data = {
            "project_info": {"project_type": "E-commerce website"},
            "functional_requirements": [
                {"name": "E-commerce website", "category": "Functional", "description": "", "evidence": "e-commerce website"},
                {"name": "Payment options", "category": "Functional", "description": "", "evidence": "payment options"},
            ],
            "non_functional_requirements": [
                {"name": "Modern design", "category": "Design", "description": "", "evidence": "modern"},
                {"name": "Fast performance", "category": "Non-Functional", "description": "", "evidence": "fast"},
                {"name": "User-friendly experience", "category": "Non-Functional", "description": "", "evidence": "user-friendly"},
            ],
            "constraints": [
                {"constraint_type": "deadline", "value": "ASAP", "evidence": "ASAP"},
            ],
            "deliverables": [],
        }
        report = detect_ambiguities(SAMPLE_ECOMMERCE_REQUEST, extraction_data=extraction_data)
        by_name = {a["requirement"]: a for a in report["assessments"]}

        self.assertEqual(by_name["E-commerce website"]["status"], "confirmed")
        self.assertEqual(by_name["Payment options"]["status"], "unclear")
        self.assertEqual(by_name["Modern design"]["status"], "unclear")
        self.assertEqual(by_name["Fast performance"]["status"], "unclear")
        self.assertEqual(by_name["User-friendly experience"]["status"], "unclear")
        self.assertEqual(by_name["Deadline: ASAP"]["status"], "unclear")

        missing_names = [m["name"] for m in report["missing_information"]]
        self.assertIn("Number of pages", missing_names)
        self.assertIn("Exact delivery date", missing_names)

    def test_contextual_resolvers_avoid_false_positives(self):
        text = "Build a modern website using the attached Figma design. Complete it by January 10, 2027."
        extraction = {
            "project_info": {"project_type": "Website"},
            "functional_requirements": [
                {"name": "Modern website", "category": "Design", "description": "", "evidence": "modern website"},
            ],
            "constraints": [
                {"constraint_type": "deadline", "value": "January 10, 2027", "evidence": "January 10, 2027"},
            ],
        }
        report = detect_ambiguities(text, extraction_data=extraction)
        by_name = {a["requirement"]: a for a in report["assessments"]}
        self.assertEqual(by_name["Modern website"]["status"], "confirmed")
        self.assertEqual(by_name["Deadline: January 10, 2027"]["status"], "confirmed")

    def test_contradiction_detection(self):
        text = "Build a website with no user registration. Every customer must create an account before purchasing."
        report = detect_ambiguities(text, extraction_data={})
        self.assertEqual(len(report["contradictions"]), 1)
        self.assertEqual(report["contradictions"][0]["priority"], "high")

    @patch("analyzer.services.requirement_extractor.generate_json")
    def test_full_pipeline_persists_to_sqlite_and_preserves_original_text(self, mock_gen):
        mock_gen.return_value = (
            json.dumps(
                {
                    "project_info": {"project_type": "E-commerce website"},
                    "functional_requirements": [
                        {
                            "name": "E-commerce website",
                            "category": "Functional",
                            "description": "Clothing store",
                            "evidence": "e-commerce website",
                        },
                        {
                            "name": "Payment options",
                            "category": "Functional",
                            "description": "Support payment options",
                            "evidence": "payment options",
                        },
                    ],
                    "constraints": [
                        {"constraint_type": "deadline", "value": "ASAP", "evidence": "ASAP"}
                    ],
                }
            ),
            "gemini-2.5-flash",
        )
        project = Project.objects.create(user=self.user, project_name="Clothing Store")
        req = ClientRequest.objects.create(project=project, original_text=SAMPLE_ECOMMERCE_REQUEST)

        analysis = run_analysis_pipeline(req, run_ai=True)
        self.assertEqual(analysis.status, Analysis.Status.AMBIGUITY_COMPLETED)
        project.refresh_from_db()
        self.assertEqual(project.status, Project.Status.AMBIGUITY_COMPLETED)
        req.refresh_from_db()
        self.assertEqual(req.original_text, SAMPLE_ECOMMERCE_REQUEST)
        self.assertGreater(ExtractedRequirement.objects.filter(analysis=analysis).count(), 0)

    def test_run_endpoint_enforces_post_and_ownership(self):
        project = Project.objects.create(user=self.user, project_name="Private Analysis")
        ClientRequest.objects.create(project=project, original_text=SAMPLE_ECOMMERCE_REQUEST)
        url = reverse("analyzer:run", kwargs={"project_pk": project.pk})

        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url, {"mode": "preprocess"}).status_code, 404)

        self.client.force_login(self.user)
        self.assertEqual(self.client.get(url).status_code, 405)
        resp = self.client.post(url, {"mode": "preprocess"})
        self.assertRedirects(resp, reverse("projects:detail", kwargs={"pk": project.pk}))
        project.refresh_from_db()
        self.assertEqual(project.status, Project.Status.PROCESSED)
