"""PDF export with ReportLab. A4, embedded font with the rupee sign, page numbers."""
import io
import re
from datetime import date
from functools import partial
from xml.sax.saxutils import escape

from django.conf import settings
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

FONT_DIR = settings.BASE_DIR / "static" / "fonts"
FONT_REGULAR = "PlusJakartaSans-Medium"
FONT_SEMIBOLD = "PlusJakartaSans-SemiBold"
FONT_BOLD = "PlusJakartaSans-Bold"

INK = colors.HexColor("#171717")
MUTED = colors.HexColor("#66666B")
RED = colors.HexColor("#DC2626")
LINE = colors.HexColor("#E4E4E7")

_fonts_registered = False


def _register_fonts():
    global _fonts_registered
    if _fonts_registered:
        return
    pdfmetrics.registerFont(TTFont(FONT_REGULAR, str(FONT_DIR / "PlusJakartaSans-Medium.ttf")))
    pdfmetrics.registerFont(TTFont(FONT_SEMIBOLD, str(FONT_DIR / "PlusJakartaSans-SemiBold.ttf")))
    pdfmetrics.registerFont(TTFont(FONT_BOLD, str(FONT_DIR / "PlusJakartaSans-Bold.ttf")))
    pdfmetrics.registerFontFamily(
        FONT_REGULAR, normal=FONT_REGULAR, bold=FONT_SEMIBOLD, italic=FONT_REGULAR, boldItalic=FONT_SEMIBOLD
    )
    pdfmetrics.registerFontFamily(
        FONT_SEMIBOLD, normal=FONT_SEMIBOLD, bold=FONT_BOLD, italic=FONT_SEMIBOLD, boldItalic=FONT_BOLD
    )
    pdfmetrics.registerFontFamily(
        FONT_BOLD, normal=FONT_BOLD, bold=FONT_BOLD, italic=FONT_BOLD, boldItalic=FONT_BOLD
    )
    _fonts_registered = True


# --- Brand mark (vector) ------------------------------------------------------
def _star(c, cx, cy, r, color):
    k = r * 0.22
    path = c.beginPath()
    path.moveTo(cx, cy + r)
    path.curveTo(cx + k, cy + k, cx + k, cy + k, cx + r, cy)
    path.curveTo(cx + k, cy - k, cx + k, cy - k, cx, cy - r)
    path.curveTo(cx - k, cy - k, cx - k, cy - k, cx - r, cy)
    path.curveTo(cx - k, cy + k, cx - k, cy + k, cx, cy + r)
    path.close()
    c.setFillColor(color)
    c.drawPath(path, stroke=0, fill=1)


def _draw_mark(c, x, y, scale):
    c.saveState()
    c.translate(x, y)
    c.scale(scale, scale)

    path = c.beginPath()
    path.moveTo(24, 20)
    path.lineTo(42, 36)
    path.lineTo(28, 5)
    path.close()
    c.setFillColor(INK)
    c.drawPath(path, stroke=0, fill=1)

    path = c.beginPath()
    path.moveTo(21, 23)
    path.lineTo(42, 36)
    path.lineTo(24, 17)
    path.close()
    c.setFillColor(RED)
    c.drawPath(path, stroke=0, fill=1)

    path = c.beginPath()
    path.moveTo(5, 28)
    path.lineTo(42, 36)
    path.lineTo(22, 23)
    path.close()
    c.setFillColor(INK)
    c.drawPath(path, stroke=0, fill=1)

    c.setLineCap(1)
    c.setStrokeColor(RED)
    c.setLineWidth(3.2)
    orbit = c.beginPath()
    orbit.moveTo(4, 20)
    orbit.curveTo(1, 10, 15, 2, 30, 4)
    orbit.curveTo(39, 5, 46, 11, 45, 19)
    c.drawPath(orbit, stroke=1, fill=0)

    c.setStrokeColor(INK)
    c.setLineWidth(3.0)
    tip = c.beginPath()
    tip.moveTo(4.8, 25)
    tip.curveTo(2.8, 22, 2.0, 19, 3.2, 16)
    c.drawPath(tip, stroke=1, fill=0)

    _star(c, 38.5, 42, 3.3, INK)
    _star(c, 44, 40, 2.0, INK)
    c.restoreState()


def _draw_wordmark(c, x, y, size):
    c.setFont(FONT_BOLD, size)
    c.setFillColor(INK)
    c.drawString(x, y, "Brief")
    width = pdfmetrics.stringWidth("Brief", FONT_BOLD, size)
    c.setFillColor(RED)
    c.drawString(x + width, y, "Ready")


def _short(text: str, limit: int) -> str:
    text = re.sub(r"\s+", " ", (text or "").strip())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "\u2026"


def _draw_header(c, title: str, first: bool):
    width, height = A4
    left = 18 * mm
    top = height - 14 * mm
    _draw_mark(c, left, top - 2, 0.5)
    _draw_wordmark(c, left + 29, top + 2, 14)
    c.setFont(FONT_REGULAR, 8.5)
    c.setFillColor(MUTED)
    c.drawRightString(width - 18 * mm, top + 4, "Project brief" if first else _short(title, 60))
    c.setStrokeColor(LINE)
    c.setLineWidth(0.7)
    c.line(left, top - 10, width - 18 * mm, top - 10)


class NumberedCanvas(pdfcanvas.Canvas):
    def __init__(self, *args, footer_title: str = "", **kwargs):
        self._footer_title = footer_title
        self._saved_page_states = []
        super().__init__(*args, **kwargs)

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        count = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_footer(count)
            pdfcanvas.Canvas.showPage(self)
        pdfcanvas.Canvas.save(self)

    def _draw_footer(self, count: int):
        width, _height = A4
        self.saveState()
        self.setStrokeColor(LINE)
        self.setLineWidth(0.6)
        self.line(18 * mm, 15 * mm, width - 18 * mm, 15 * mm)
        self.setFont(FONT_REGULAR, 8)
        self.setFillColor(MUTED)
        self.drawString(18 * mm, 10.5 * mm, "BriefReady  \u00b7  " + _short(self._footer_title, 55))
        self.drawRightString(width - 18 * mm, 10.5 * mm, f"Page {self._pageNumber} of {count}")
        self.restoreState()


# --- Content -----------------------------------------------------------------
def _styles():
    body = ParagraphStyle(
        "body", fontName=FONT_REGULAR, fontSize=9.8, leading=14.4, textColor=INK, spaceAfter=3
    )
    return {
        "title": ParagraphStyle(
            "title", fontName=FONT_BOLD, fontSize=20, leading=25, textColor=INK, spaceAfter=4
        ),
        "meta": ParagraphStyle(
            "meta", fontName=FONT_REGULAR, fontSize=9, leading=13, textColor=MUTED, spaceAfter=8
        ),
        "h2": ParagraphStyle(
            "h2", fontName=FONT_BOLD, fontSize=12, leading=15, textColor=INK, spaceBefore=13, spaceAfter=5
        ),
        "h2_first": ParagraphStyle(
            "h2_first", fontName=FONT_BOLD, fontSize=12, leading=15, textColor=INK, spaceBefore=2, spaceAfter=5
        ),
        "body": body,
        "bullet": ParagraphStyle(
            "bullet",
            parent=body,
            leftIndent=13,
            bulletIndent=1,
            bulletFontName=FONT_SEMIBOLD,
            bulletFontSize=9.8,
        ),
        "small": ParagraphStyle(
            "small", fontName=FONT_REGULAR, fontSize=8.4, leading=11.5, textColor=MUTED, spaceBefore=1.5
        ),
        "empty": ParagraphStyle(
            "empty", fontName=FONT_REGULAR, fontSize=9.6, leading=13, textColor=MUTED
        ),
    }


def _para_text(text: str) -> str:
    return escape(str(text or "")).replace("\r\n", "\n").replace("\n", "<br/>")


def _checklist_row(item: dict, style_body, style_small):
    content_width = A4[0] - 36 * mm
    box = Table([[""]], colWidths=[3.8 * mm], rowHeights=[3.8 * mm])
    box.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 0.8, INK),
                ("BACKGROUND", (0, 0), (-1, -1), colors.white),
            ]
        )
    )
    text = (item.get("text") or "").strip()
    done_when = (item.get("done_when") or "").strip() or "To be confirmed"
    cell = []
    if text:
        cell.append(Paragraph(_para_text(text), style_body))
    cell.append(Paragraph(escape(f"Done when: {done_when}"), style_small))
    row = Table([[box, cell]], colWidths=[6.5 * mm, content_width - 6.5 * mm])
    row.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("LEFTPADDING", (1, 0), (1, 0), 3),
                ("TOPPADDING", (0, 0), (0, 0), 1.2),
            ]
        )
    )
    return row


def _build_story(brief, sections: list[dict], today: date):
    styles = _styles()
    story = [Paragraph(_para_text(brief.title or "Untitled brief"), styles["title"])]
    meta = "  \u00b7  ".join(
        [brief.project_type or "Project", f"Status: {brief.state_label}", f"Date: {today:%d %B %Y}"]
    )
    story.append(Paragraph(escape(meta), styles["meta"]))

    first = True
    for entry in sections:
        title = str(entry.get("title") or "").strip() or "Section"
        key = str(entry.get("key") or "")
        items = [
            item
            for item in (entry.get("items") or [])
            if (item.get("text") or "").strip() or (item.get("done_when") or "").strip()
        ]
        story.append(Paragraph(_para_text(title), styles["h2_first" if first else "h2"]))
        first = False

        if not items:
            story.append(Paragraph("To be confirmed.", styles["empty"]))
            continue

        if key == "deliverables":
            for item in items:
                story.append(_checklist_row(item, styles["body"], styles["small"]))
                story.append(Spacer(1, 3))
        elif key == "outstanding_questions":
            for number, item in enumerate(items, start=1):
                text = item.get("text") or ""
                story.append(Paragraph(_para_text(text), styles["bullet"], bulletText=f"{number}."))
                story.append(Spacer(1, 1.5))
        elif len(items) == 1:
            story.append(Paragraph(_para_text(items[0].get("text") or ""), styles["body"]))
        else:
            for item in items:
                story.append(
                    Paragraph(_para_text(item.get("text") or ""), styles["bullet"], bulletText="\u2022")
                )
                story.append(Spacer(1, 1.5))
    return story


def _sections_for_export(brief, payload) -> list[dict]:
    if isinstance(payload, list) and payload:
        result = []
        for entry in payload:
            if not isinstance(entry, dict):
                continue
            items = []
            for item in entry.get("items") or []:
                if not isinstance(item, dict):
                    continue
                items.append(
                    {
                        "text": str(item.get("text") or "")[:4000],
                        "done_when": str(item.get("done_when") or "")[:500],
                    }
                )
            result.append(
                {
                    "key": str(entry.get("key") or "")[:60],
                    "title": str(entry.get("title") or "")[:120],
                    "items": items,
                }
            )
        if result:
            return result
    return [
        {"key": section.key, "title": section.title, "items": section.items}
        for section in brief.sections.all()
    ]


def clean_filename(title: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "-", (title or "").strip()).strip("-").lower()
    cleaned = cleaned[:60].strip("-")
    return f"{cleaned or 'briefready-brief'}.pdf"


def render_brief_pdf(brief, sections_payload=None, score=None) -> tuple[bytes, str]:
    """Return (pdf bytes, filename). Uses the editor's current content when given."""
    _register_fonts()
    sections = _sections_for_export(brief, sections_payload)
    today = date.today()
    title = brief.title or "Untitled brief"
    buffer = io.BytesIO()

    doc = BaseDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=31 * mm,
        bottomMargin=20 * mm,
        title=title,
        author="BriefReady",
        subject="Project brief",
    )
    frame = Frame(
        doc.leftMargin,
        doc.bottomMargin,
        doc.width,
        doc.height,
        id="main",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )

    def on_page(canvas_obj, _doc):
        _draw_header(canvas_obj, title, _doc.page == 1)

    doc.addPageTemplates([PageTemplate(id="page", frames=[frame], onPage=on_page)])
    story = _build_story(brief, sections, today)
    if score and score.get("percent") is not None:
        story.insert(
            2,
            Paragraph(
                escape(f"Requirements completeness: {score['percent']}% ({score['band']})"),
                _styles()["meta"],
            ),
        )
    doc.build(story, canvasmaker=partial(NumberedCanvas, footer_title=title))
    return buffer.getvalue(), clean_filename(title)
