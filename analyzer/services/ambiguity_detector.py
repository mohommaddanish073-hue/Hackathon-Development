"""Phase 10 Hybrid Ambiguity Detection Engine.

Combines:
1. Context-aware Python rule checks (design, performance, vague deadlines,
   incomplete integrations, contradictions).
2. Evidence verification status from Phase 9.
3. Relevant missing-information checks per project type.
4. Strict Pydantic validation via `AmbiguityReport`.
"""

import re
from typing import Any

from analyzer.schemas.ambiguity import (
    AmbiguityAssessment,
    AmbiguityReport,
    Contradiction,
    MissingInformation,
)

from .evidence_validator import verify_evidence

RULE_TERMS = {
    "design_terms": [
        "modern",
        "attractive",
        "beautiful",
        "professional",
        "stylish",
        "aesthetic",
        "nice",
        "cool",
        "eye-catching",
    ],
    "performance_terms": [
        "fast",
        "smooth",
        "high performance",
        "quick",
        "lag-free",
        "scalable",
    ],
    "usability_terms": [
        "user-friendly",
        "user friendly",
        "easy to use",
        "intuitive",
        "simple",
    ],
    "vague_deadlines": [
        "asap",
        "soon",
        "as quickly as possible",
        "as soon as possible",
        "urgent",
        "urgently",
        "at the earliest",
    ],
    "incomplete_payment": [
        "payment",
        "payments",
    ],
}

DESIGN_CONTEXT_RESOLVERS = re.compile(
    r"\b(?:figma|brand\s+guidelines|wireframes?|mockups?|reference\s+website|attached\s+design|style\s+guide)\b",
    flags=re.IGNORECASE,
)

SPECIFIC_PAYMENT_PROVIDERS = re.compile(
    r"\b(?:razorpay|stripe|paypal|paytm|upi|phonepe|google\s+pay|gpay|credit\s+card|debit\s+card|net\s+banking)\b",
    flags=re.IGNORECASE,
)

EXPLICIT_DATE_RESOLVER = re.compile(
    r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|"
    r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
    r"\s+\d{1,2}(?:st|nd|rd|th)?(?:,?\s+\d{4})?)\b",
    flags=re.IGNORECASE,
)


def _has_term(text: str, terms: list[str]) -> list[str]:
    lowered = text.lower()
    return [term for term in terms if re.search(rf"\b{re.escape(term)}\b", lowered)]


def _detect_contradictions(original_text: str) -> list[Contradiction]:
    """Detect common conflicting instructions inside the original request."""
    contradictions: list[Contradiction] = []
    lowered = original_text.lower()

    no_reg = re.search(
        r"\b(?:no\s+user\s+registration|without\s+registration|no\s+login|no\s+account(?:s)?\s+needed)\b",
        lowered,
    )
    must_reg = re.search(
        r"\b(?:must\s+create\s+an\s+account|require(?:s|d)?\s+(?:login|registration|account)|account\s+before\s+purchasing)\b",
        lowered,
    )
    if no_reg and must_reg:
        contradictions.append(
            Contradiction(
                statement_a="No user registration / login requested",
                evidence_a=original_text[no_reg.start() : no_reg.end()],
                statement_b="Account / login required",
                evidence_b=original_text[must_reg.start() : must_reg.end()],
                explanation="The request says both that users should not register and that an account is required.",
                priority="high",
            )
        )

    static_only = re.search(r"\b(?:static\s+website|html\s+only)\b", lowered)
    dynamic_need = re.search(
        r"\b(?:payment|checkout|admin\s+panel|database|user\s+login|authentication)\b",
        lowered,
    )
    if static_only and dynamic_need:
        contradictions.append(
            Contradiction(
                statement_a="Static-only website mentioned",
                evidence_a=original_text[static_only.start() : static_only.end()],
                statement_b="Dynamic backend functionality mentioned",
                evidence_b=original_text[dynamic_need.start() : dynamic_need.end()],
                explanation="A purely static HTML website cannot handle payments, logins, or databases without backend services.",
                priority="high",
            )
        )

    return contradictions


def _assess_item(
    name: str,
    category: str,
    description: str,
    evidence: str,
    evidence_status: str,
    original_text: str,
    additional_context: str,
) -> AmbiguityAssessment:
    combined_context = f"{original_text}\n{additional_context}".strip()
    # Evaluate the requirement itself, not its evidence quote: evidence may
    # contain vague words from the surrounding sentence (false positives).
    # Evaluate the requirement name only: descriptions and evidence quotes can
    # contain vague words from the surrounding sentence and cause false positives.
    item_text = name.strip() or (evidence or "")
    rule_flags: list[str] = []
    missing_details: list[str] = []

    if evidence_status == "not_found":
        return AmbiguityAssessment(
            requirement=name,
            category=category,
            evidence=evidence or None,
            evidence_status="not_found",
            status="unclear",
            reason="The quoted evidence could not be verified verbatim in the original client message.",
            missing_details=["Manual verification against original client message"],
            priority="medium",
            confidence=0.6,
            rule_flags=["unverified_evidence"],
        )

    design_hits = _has_term(item_text, RULE_TERMS["design_terms"])
    if design_hits and not DESIGN_CONTEXT_RESOLVERS.search(combined_context):
        rule_flags.append("subjective_design")
        missing_details.extend(
            ["Preferred design style", "Reference websites or Figma designs", "Brand colours"]
        )
        return AmbiguityAssessment(
            requirement=name,
            category=category,
            evidence=evidence or None,
            evidence_status=evidence_status,
            status="unclear",
            reason=f"The design term ({', '.join(design_hits)}) is subjective and no visual reference or design criteria were provided.",
            missing_details=missing_details,
            priority="medium",
            confidence=0.9,
            rule_flags=rule_flags,
        )

    perf_hits = _has_term(item_text, RULE_TERMS["performance_terms"])
    if perf_hits:
        rule_flags.append("vague_performance")
        missing_details.extend(["Target page load time", "Expected concurrent users"])
        return AmbiguityAssessment(
            requirement=name,
            category=category,
            evidence=evidence or None,
            evidence_status=evidence_status,
            status="unclear",
            reason=f"The performance goal ({', '.join(perf_hits)}) lacks measurable targets.",
            missing_details=missing_details,
            priority="low",
            confidence=0.86,
            rule_flags=rule_flags,
        )

    ux_hits = _has_term(item_text, RULE_TERMS["usability_terms"])
    if ux_hits:
        rule_flags.append("vague_usability")
        missing_details.extend(["Target user devices", "Key user flows to prioritise"])
        return AmbiguityAssessment(
            requirement=name,
            category=category,
            evidence=evidence or None,
            evidence_status=evidence_status,
            status="unclear",
            reason=f"The usability description ({', '.join(ux_hits)}) is subjective without concrete acceptance criteria.",
            missing_details=missing_details,
            priority="low",
            confidence=0.82,
            rule_flags=rule_flags,
        )

    deadline_hits = _has_term(item_text, RULE_TERMS["vague_deadlines"])
    if deadline_hits and not EXPLICIT_DATE_RESOLVER.search(combined_context):
        rule_flags.append("vague_deadline")
        missing_details.append("Exact target delivery date or milestone schedule")
        return AmbiguityAssessment(
            requirement=name,
            category=category,
            evidence=evidence or None,
            evidence_status=evidence_status,
            status="unclear",
            reason=f"The deadline wording ({', '.join(deadline_hits)}) does not provide a specific delivery date.",
            missing_details=missing_details,
            priority="high",
            confidence=0.95,
            rule_flags=rule_flags,
        )

    payment_hits = _has_term(item_text, RULE_TERMS["incomplete_payment"])
    if payment_hits and not SPECIFIC_PAYMENT_PROVIDERS.search(combined_context):
        rule_flags.append("unspecified_integration")
        missing_details.extend(
            ["Specific payment provider(s) (e.g., Razorpay, Stripe, UPI)", "Refund/tax handling requirements"]
        )
        return AmbiguityAssessment(
            requirement=name,
            category=category,
            evidence=evidence or None,
            evidence_status=evidence_status,
            status="unclear",
            reason="Payment functionality is requested at a high level, but exact payment methods or provider are not specified.",
            missing_details=missing_details,
            priority="high",
            confidence=0.91,
            rule_flags=rule_flags,
        )

    return AmbiguityAssessment(
        requirement=name,
        category=category,
        evidence=evidence or None,
        evidence_status=evidence_status,
        status="confirmed",
        reason="Explicitly stated in the client request with supporting evidence.",
        missing_details=[],
        priority="low",
        confidence=0.9,
        rule_flags=rule_flags,
    )


def _detect_missing_information(
    original_text: str,
    additional_context: str,
    extraction_data: dict[str, Any],
) -> list[MissingInformation]:
    """Identify relevant project-level details missing from the client request."""
    combined = f"{original_text}\n{additional_context}".lower()
    missing: list[MissingInformation] = []
    project_type = (extraction_data.get("project_info") or {}).get("project_type") or ""
    is_ecommerce = "commerce" in combined or "commerce" in project_type.lower() or "shop" in combined
    is_website = is_ecommerce or "website" in combined or "web app" in combined or "landing page" in combined

    if is_website and not re.search(r"\b\d+\s+pages?\b|number of pages|single page|multi-page", combined):
        missing.append(
            MissingInformation(
                name="Number of pages",
                category="Project Info",
                evidence=None,
                reason="The request does not mention how many pages or sections are needed.",
                priority="medium",
                relevance_note="Affects design effort, navigation structure, and development estimate.",
            )
        )

    if is_ecommerce:
        if not re.search(r"\bcatalog(?:ue)?\b|\b\d+\s+products?\b|product\s+list", combined):
            missing.append(
                MissingInformation(
                    name="Product catalogue details",
                    category="Functional",
                    evidence=None,
                    reason="No product count, categories, or variants (e.g., sizes/colours) were provided.",
                    priority="high",
                    relevance_note="Needed to plan the database schema and store filtering.",
                )
            )
        if not re.search(r"\bimages?\b|\bphotos?\b|\bcontent\b", combined):
            missing.append(
                MissingInformation(
                    name="Product images and content",
                    category="Deliverable",
                    evidence=None,
                    reason="It is unclear who will supply product photos, descriptions, and copy.",
                    priority="medium",
                    relevance_note="Prevents launch delays waiting for assets.",
                )
            )
        if not re.search(r"\bshipping\b|\bdelivery\b|\bcourier\b", combined):
            missing.append(
                MissingInformation(
                    name="Shipping requirements",
                    category="Functional",
                    evidence=None,
                    reason="No delivery zones, shipping charges, or courier integration details are mentioned.",
                    priority="medium",
                    relevance_note="Important for checkout flow and order fulfillment.",
                )
            )
        if not re.search(r"\badmin\b|\bmanage\s+orders?\b|\bdashboard\b", combined):
            missing.append(
                MissingInformation(
                    name="Admin management requirements",
                    category="Functional",
                    evidence=None,
                    reason="It is not specified whether the owner needs an admin panel to manage products and orders.",
                    priority="high",
                    relevance_note="Significantly impacts backend scope and timeline.",
                )
            )

    if not EXPLICIT_DATE_RESOLVER.search(combined) and not re.search(r"\bwithin\s+\d+\s+(?:day|week|month)", combined):
        missing.append(
            MissingInformation(
                name="Exact delivery date",
                category="Constraint",
                evidence=None,
                reason="No specific target calendar date or duration is provided.",
                priority="high",
                relevance_note="Required to plan milestones and feasibility.",
            )
        )

    return missing


def detect_ambiguities(
    original_text: str,
    additional_context: str = "",
    extraction_data: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run hybrid rule-based + evidence-aware ambiguity detection."""
    extraction_data = extraction_data or {}
    assessments: list[AmbiguityAssessment] = []

    all_items: list[tuple[str, str, str, str, str]] = []
    for req in extraction_data.get("functional_requirements", []):
        ev = req.get("evidence", "")
        ev_status = (req.get("evidence_ref") or {}).get("validation_status") or verify_evidence(original_text, ev)["validation_status"]
        all_items.append((req["name"], req.get("category", "Functional"), req.get("description", ""), ev, ev_status))

    for req in extraction_data.get("non_functional_requirements", []):
        ev = req.get("evidence", "")
        ev_status = (req.get("evidence_ref") or {}).get("validation_status") or verify_evidence(original_text, ev)["validation_status"]
        all_items.append((req["name"], req.get("category", "Non-Functional"), req.get("description", ""), ev, ev_status))

    for con in extraction_data.get("constraints", []):
        ev = con.get("evidence", "")
        ev_status = (con.get("evidence_ref") or {}).get("validation_status") or verify_evidence(original_text, ev)["validation_status"]
        all_items.append((f"{con.get('constraint_type', 'constraint').title()}: {con.get('value', '')}", "Constraint", con.get("value", ""), ev, ev_status))

    for deliv in extraction_data.get("deliverables", []):
        ev = deliv.get("evidence", "")
        ev_status = (deliv.get("evidence_ref") or {}).get("validation_status") or verify_evidence(original_text, ev)["validation_status"]
        all_items.append((deliv["name"], "Deliverable", deliv.get("description", ""), ev, ev_status))

    # Deduplicate by lowercase name while preserving order.
    seen_names: set[str] = set()
    for name, category, desc, ev, ev_status in all_items:
        norm_name = name.strip().lower()
        if not norm_name or norm_name in seen_names:
            continue
        seen_names.add(norm_name)
        assessments.append(
            _assess_item(
                name=name,
                category=category,
                description=desc,
                evidence=ev,
                evidence_status=ev_status,
                original_text=original_text,
                additional_context=additional_context,
            )
        )

    missing_info = _detect_missing_information(original_text, additional_context, extraction_data)
    contradictions = _detect_contradictions(original_text)

    summary = {
        "confirmed": sum(1 for a in assessments if a.status == "confirmed"),
        "unclear": sum(1 for a in assessments if a.status == "unclear"),
        "missing": len(missing_info),
        "contradictions": len(contradictions),
    }

    report = AmbiguityReport(
        assessments=assessments,
        missing_information=missing_info,
        contradictions=contradictions,
        summary=summary,
    )
    return report.model_dump()
