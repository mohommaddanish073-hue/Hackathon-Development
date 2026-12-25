"""ReportLab-based PDF export services for CLARUS.

These helpers are intentionally kept free of Django request handling so they
can be reused by views and tested independently. They return raw PDF bytes.
"""

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    ListFlowable,
    ListItem,
)


CLARUS_BRAND = "CLARUS"
TAGLINE = "Clarity Before Creativity."


def _base_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="ClarusTitle",
            parent=styles["Title"],
            textColor=colors.HexColor("#1f2937"),
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ClarusHeading",
            parent=styles["Heading2"],
            textColor=colors.HexColor("#111827"),
            spaceBefore=10,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ClarusBody",
            parent=styles["BodyText"],
            fontSize=10,
            leading=14,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="ClarusSmall",
            parent=styles["BodyText"],
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#4b5563"),
        )
    )
    return styles


def _footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#6b7280"))
    canvas.drawString(20 * mm, 12 * mm, f"{CLARUS_BRAND} - {TAGLINE}")
    canvas.drawRightString(190 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()


def _doc():
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=20 * mm,
        title=CLARUS_BRAND,
    )
    return doc, buf


def _safe(text):
    if text is None:
        return ""
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_analysis_report_pdf(analysis) -> bytes:
    styles = _base_styles()
    doc, buf = _doc()
    story = []
    project = analysis.client_request.project
    story.append(Paragraph(f"{CLARUS_BRAND} Analysis Report", styles["ClarusTitle"]))
    story.append(Paragraph(TAGLINE, styles["ClarusSmall"]))
    story.append(Spacer(1, 6 * mm))

    meta = [
        ["Project", _safe(project.project_name)],
        ["Analysis Status", _safe(analysis.get_status_display())],
        ["Analysis Date", analysis.created_at.strftime("%d %b %Y, %H:%M")],
        ["Original Request", _safe(analysis.client_request.original_text)[:500]],
    ]
    t = Table(meta, colWidths=[40 * mm, 130 * mm])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#f3f4f6")),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d1d5db")),
                ("PADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(t)
    story.append(Spacer(1, 6 * mm))

    summary = (analysis.ambiguity_data or {}).get("summary", {})
    story.append(Paragraph("Summary", styles["ClarusHeading"]))
    summ = [
        ["Metric", "Count"],
        ["Total Requirements", str(summary.get("total", len(analysis.requirements.all())))],
        ["Confirmed", str(summary.get("confirmed", 0))],
        ["Unclear", str(summary.get("unclear", 0))],
        ["Missing", str(summary.get("missing", 0))],
        ["Contradictions", str(summary.get("contradictions", 0))],
    ]
    st = Table(summ, colWidths=[90 * mm, 40 * mm])
    st.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e5e7eb")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d1d5db")),
                ("PADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(st)
    story.append(Spacer(1, 6 * mm))

    # Requirements by classification
    for cls_label, cls_val in (("Confirmed", "confirmed"), ("Unclear", "unclear"), ("Missing", "missing")):
        reqs = [r for r in analysis.requirements.all() if r.classification == cls_val]
        if not reqs:
            continue
        story.append(Paragraph(f"{cls_label} Requirements", styles["ClarusHeading"]))
        rows = [["Name", "Category", "Evidence", "Reason"]]
        for r in reqs:
            rows.append(
                [
                    _safe(r.name),
                    _safe(r.category),
                    _safe(r.evidence_quote) or "Not mentioned",
                    _safe(r.reason),
                ]
            )
        rt = Table(rows, colWidths=[45 * mm, 30 * mm, 50 * mm, 45 * mm], repeatRows=1)
        rt.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e5e7eb")),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8),
                    ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d1d5db")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 3),
                ]
            )
        )
        story.append(rt)
        story.append(Spacer(1, 4 * mm))

    contradictions = (analysis.ambiguity_data or {}).get("contradictions", [])
    if contradictions:
        story.append(Paragraph("Contradictions", styles["ClarusHeading"]))
        for c in contradictions:
            story.append(
                Paragraph(
                    f"<b>{_safe(c.get('statement_a'))}</b> ({_safe(c.get('evidence_a'))}) vs. "
                    f"<b>{_safe(c.get('statement_b'))}</b> ({_safe(c.get('evidence_b'))}). "
                    f"{_safe(c.get('explanation'))}",
                    styles["ClarusBody"],
                )
            )

    missing_info = (analysis.ambiguity_data or {}).get("missing_information", [])
    if missing_info:
        story.append(Paragraph("Missing Information", styles["ClarusHeading"]))
        items = [ListItem(Paragraph(_safe(m.get("name", m) if isinstance(m, dict) else m), styles["ClarusBody"])) for m in missing_info]
        story.append(ListFlowable(items, bulletType="bullet"))

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buf.getvalue()


def build_brief_pdf(analysis) -> bytes:
    styles = _base_styles()
    doc, buf = _doc()
    story = []
    project = analysis.client_request.project
    brief = getattr(analysis, "brief", None)
    title = (brief.title if brief else "") or f"Project Brief - {project.project_name}"
    story.append(Paragraph(f"{CLARUS_BRAND} Project Brief", styles["ClarusTitle"]))
    story.append(Paragraph(TAGLINE, styles["ClarusSmall"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(_safe(title), styles["ClarusHeading"]))
    story.append(
        Paragraph(
            f"Project: {_safe(project.project_name)} · Generated: {analysis.created_at.strftime('%d %b %Y')}",
            styles["ClarusSmall"],
        )
    )
    story.append(Spacer(1, 6 * mm))

    sections = (brief.sections if brief else {}) or {}
    # Friendly order
    order = [
        "overview",
        "objective",
        "confirmed_requirements",
        "approved_deliverables",
        "technical_constraints",
        "timeline",
        "unresolved_details",
        "clarification_notes",
        "additional_notes",
    ]
    labels = {
        "overview": "Project Overview",
        "objective": "Project Objective",
        "confirmed_requirements": "Confirmed Requirements",
        "approved_deliverables": "Approved Deliverables",
        "technical_constraints": "Technical Constraints",
        "timeline": "Timeline",
        "unresolved_details": "Unresolved Details",
        "clarification_notes": "Clarification Notes",
        "additional_notes": "Additional Notes",
    }

    def render_value(key, value):
        if isinstance(value, list):
            items = [ListItem(Paragraph(_safe(v), styles["ClarusBody"])) for v in value]
            story.append(ListFlowable(items, bulletType="bullet"))
        elif isinstance(value, dict):
            for k, v in value.items():
                story.append(Paragraph(f"<b>{_safe(k)}</b>: {_safe(v)}", styles["ClarusBody"]))
        else:
            story.append(Paragraph(_safe(value) or "—", styles["ClarusBody"]))

    for key in order:
        if key in sections:
            story.append(Paragraph(labels.get(key, key.replace("_", " ").title()), styles["ClarusHeading"]))
            render_value(key, sections[key])
    # Any extra sections
    for key, value in sections.items():
        if key not in order:
            story.append(Paragraph(key.replace("_", " ").title(), styles["ClarusHeading"]))
            render_value(key, value)

    if not sections:
        story.append(Paragraph("No brief sections available yet. Generate a brief first.", styles["ClarusBody"]))

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buf.getvalue()


def build_checklist_pdf(analysis) -> bytes:
    styles = _base_styles()
    doc, buf = _doc()
    story = []
    project = analysis.client_request.project
    items = list(analysis.checklist_items.all()) if hasattr(analysis, "checklist_items") else []
    if not items:
        from analyzer.models import ChecklistItem

        items = list(ChecklistItem.objects.filter(analysis=analysis))

    story.append(Paragraph(f"{CLARUS_BRAND} Deliverables Checklist", styles["ClarusTitle"]))
    story.append(Paragraph(TAGLINE, styles["ClarusSmall"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(_safe(project.project_name), styles["ClarusHeading"]))
    done = sum(1 for i in items if i.status == "completed")
    story.append(
        Paragraph(f"Progress: {done}/{len(items)} completed", styles["ClarusSmall"])
    )
    story.append(Spacer(1, 6 * mm))

    rows = [["#", "Task", "Category", "Priority", "Status"]]
    for idx, item in enumerate(items, start=1):
        rows.append(
            [
                str(idx),
                _safe(item.title),
                _safe(item.category),
                _safe(item.priority).title(),
                _safe(item.get_status_display() if hasattr(item, "get_status_display") else item.status),
            ]
        )
    t = Table(rows, colWidths=[10 * mm, 75 * mm, 30 * mm, 25 * mm, 30 * mm], repeatRows=1)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e5e7eb")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d1d5db")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("PADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    story.append(t)
    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buf.getvalue()