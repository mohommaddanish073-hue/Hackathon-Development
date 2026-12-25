"""Pipeline orchestrator connecting Phase 8 -> Phase 9 -> Phase 10."""

from django.db import transaction

from analyzer.models import Analysis, ExtractedRequirement
from projects.models import ClientRequest, Project

from .ambiguity_detector import detect_ambiguities
from .evidence_validator import verify_evidence
from .requirement_extractor import extract_requirements
from .text_processor import process_client_text


def run_analysis_pipeline(
    client_request: ClientRequest,
    *,
    run_ai: bool = True,
) -> Analysis:
    """Execute text processing, optional Gemini extraction, and ambiguity detection.

    Updates `Analysis` and `Project.status` honestly without ever modifying
    `client_request.original_text`.
    """
    project = client_request.project
    analysis, _ = Analysis.objects.get_or_create(client_request=client_request)

    # Reset any stale output from a previous (possibly failed) run so re-runs
    # never present outdated requirements or ambiguity data as current.
    analysis.processed_data = {}
    analysis.extraction_data = {}
    analysis.ambiguity_data = {}
    analysis.ai_model = ""
    analysis.extraction_validation_status = ""
    analysis.error_message = ""
    analysis.requirements.all().delete()
    analysis.save(
        update_fields=[
            "processed_data",
            "extraction_data",
            "ambiguity_data",
            "ai_model",
            "extraction_validation_status",
            "error_message",
            "updated_at",
        ]
    )

    project.status = Project.Status.PROCESSING
    project.save(update_fields=["status", "updated_at"])

    analysis.status = Analysis.Status.PROCESSING
    analysis.error_message = ""
    analysis.save(update_fields=["status", "error_message", "updated_at"])

    # Phase 8: Text Processing Engine
    processed = process_client_text(client_request.original_text)
    analysis.processed_data = processed
    if processed.get("processing_status") != "completed":
        analysis.status = Analysis.Status.FAILED
        analysis.error_message = processed.get("error", "Text processing failed.")
        analysis.save(update_fields=["processed_data", "status", "error_message", "updated_at"])
        project.status = Project.Status.FAILED
        project.save(update_fields=["status", "updated_at"])
        return analysis

    analysis.status = Analysis.Status.PROCESSED
    analysis.save(update_fields=["processed_data", "status", "updated_at"])
    project.status = Project.Status.PROCESSED
    project.save(update_fields=["status", "updated_at"])

    if not run_ai:
        return analysis

    # Phase 9: AI Requirement Extraction
    extraction_result = extract_requirements(
        original_text=client_request.original_text,
        additional_context=client_request.additional_context,
        processed_data=processed,
    )
    analysis.ai_model = extraction_result.get("model", "")
    analysis.extraction_validation_status = extraction_result.get("validation_status", "")

    if extraction_result.get("status") != "completed":
        analysis.status = Analysis.Status.FAILED
        analysis.error_message = extraction_result.get("error", "AI extraction failed.")
        analysis.save(
            update_fields=[
                "ai_model",
                "extraction_validation_status",
                "status",
                "error_message",
                "updated_at",
            ]
        )
        project.status = Project.Status.FAILED
        project.save(update_fields=["status", "updated_at"])
        return analysis

    extraction_data = extraction_result["data"]
    analysis.extraction_data = extraction_data
    analysis.status = Analysis.Status.EXTRACTION_COMPLETED
    analysis.save(
        update_fields=[
            "extraction_data",
            "ai_model",
            "extraction_validation_status",
            "status",
            "updated_at",
        ]
    )
    project.status = Project.Status.EXTRACTION_COMPLETED
    project.save(update_fields=["status", "updated_at"])

    # Phase 10: Hybrid Ambiguity Detection
    ambiguity_data = detect_ambiguities(
        original_text=client_request.original_text,
        additional_context=client_request.additional_context,
        extraction_data=extraction_data,
    )

    with transaction.atomic():
        analysis.ambiguity_data = ambiguity_data
        analysis.status = Analysis.Status.AMBIGUITY_COMPLETED
        analysis.save(update_fields=["ambiguity_data", "status", "updated_at"])

        analysis.requirements.all().delete()
        for item in ambiguity_data.get("assessments", []):
            ev_quote = item.get("evidence") or ""
            ev_check = verify_evidence(client_request.original_text, ev_quote)
            ExtractedRequirement.objects.create(
                analysis=analysis,
                name=item["requirement"],
                category=item.get("category", "Functional"),
                description="",
                evidence_quote=ev_check["quote"],
                evidence_start=ev_check["start"],
                evidence_end=ev_check["end"],
                evidence_status=item.get("evidence_status", ev_check["validation_status"]),
                ai_classification=item["status"],
                classification=item["status"],
                priority=item.get("priority", "medium"),
                reason=item.get("reason", ""),
                missing_details=item.get("missing_details", []),
                confidence=item.get("confidence"),
            )

        for missing in ambiguity_data.get("missing_information", []):
            ExtractedRequirement.objects.create(
                analysis=analysis,
                name=missing["name"],
                category=missing.get("category", "Project Info"),
                description=missing.get("relevance_note", ""),
                evidence_quote="",
                evidence_status=ExtractedRequirement.EvidenceStatus.NOT_APPLICABLE,
                classification=ExtractedRequirement.Classification.MISSING,
                priority=missing.get("priority", "medium"),
                reason=missing.get("reason", ""),
                missing_details=[],
                confidence=None,
            )

        project.status = Project.Status.AMBIGUITY_COMPLETED
        project.save(update_fields=["status", "updated_at"])

    return analysis
