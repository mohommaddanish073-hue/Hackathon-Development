"""Analysis pipeline: rules, Gemini, validation, quote check, cleaning, saving."""
import re

from django.conf import settings
from django.db import transaction

from briefs import models
from briefs.services import briefgen, demo, gemini, questions, rules

PROJECT_TYPES = ["Website", "Logo", "Graphic Design", "Thumbnail", "Video Editing", "Writing", "Other"]

_QUOTE_MAP = {}
_QUOTE_MAP.update({ord(ch): "'" for ch in "\u2018\u2019\u201a\u201b\u2032`\u00b4"})
_QUOTE_MAP.update({ord(ch): '"' for ch in "\u201c\u201d\u201e\u201f\u00ab\u00bb\u2033"})


def _map_char(ch: str) -> str:
    return _QUOTE_MAP.get(ord(ch), ch.lower())


def build_normalized(text: str):
    """Lowercase, unify quote marks and collapse spaces. Keep a map to original positions."""
    chars, starts, ends = [], [], []
    prev_space = False
    for index, ch in enumerate(text):
        mapped = _map_char(ch)
        if mapped == " ":
            if not chars or prev_space:
                continue
            prev_space = True
        else:
            prev_space = False
        chars.append(mapped)
        starts.append(index)
        ends.append(index + 1)
    if chars and chars[-1] == " ":
        chars.pop()
        starts.pop()
        ends.pop()
    return "".join(chars), starts, ends


def normalize_quote(quote: str) -> str:
    norm, _, _ = build_normalized(quote or "")
    return norm


def find_quote(request_text: str, quote: str):
    """Return (start, end) of the quote in the original text, or None."""
    needle = normalize_quote(quote)
    if not needle:
        return None
    haystack, starts, ends = build_normalized(request_text or "")
    pos = haystack.find(needle)
    if pos == -1:
        return None
    return starts[pos], ends[pos + len(needle) - 1]


def highlight_segments(text: str, points) -> list[dict]:
    """Split the request into plain and highlighted pieces for verified quotes."""
    ranges = []
    for point in points:
        if (
            point.quote
            and point.quote_start is not None
            and point.quote_end is not None
            and point.status in (models.Point.STATUS_CONFIRMED, models.Point.STATUS_UNCLEAR)
            and 0 <= point.quote_start < point.quote_end <= len(text)
        ):
            ranges.append((point.quote_start, point.quote_end, point.id))
    if not ranges:
        return [{"text": text, "pids": ""}]
    ranges.sort(key=lambda item: (item[0], -item[1]))
    merged = []
    for start, end, pid in ranges:
        if merged and start < merged[-1]["end"]:
            merged[-1]["end"] = max(merged[-1]["end"], end)
            merged[-1]["pids"].append(pid)
        else:
            merged.append({"start": start, "end": end, "pids": [pid]})
    segments = []
    cursor = 0
    for item in merged:
        if item["start"] > cursor:
            segments.append({"text": text[cursor:item["start"]], "pids": ""})
        segments.append(
            {"text": text[item["start"]:item["end"]], "pids": " ".join(str(p) for p in item["pids"])}
        )
        cursor = item["end"]
    if cursor < len(text):
        segments.append({"text": text[cursor:], "pids": ""})
    return segments


def _rank(status: str) -> int:
    return {"missing": 0, "unclear": 1, "confirmed": 2}.get(status, 0)


def _number_tokens(text: str) -> set[str]:
    return {token.replace(",", "").lower() for token in re.findall(r"\d[\d,.]*", text or "")}


def overview_is_safe(overview: str, request_text: str) -> bool:
    text = (overview or "").strip()
    if len(text) < 15 or len(text) > 400:
        return False
    if any(word["word"].lower() in text.lower() for word in rules.find_vague_words(text)):
        return False
    return _number_tokens(text) <= _number_tokens(request_text)


def clean_reply(reply, request_text: str, requested_type: str, user_title: str = "") -> dict:
    """Verify quotes, clean statuses, merge duplicates and build the overview."""
    points = []
    for raw in reply.points:
        category = re.sub(r"\s+", " ", raw.category).strip()[:90]
        status = raw.status
        value = (raw.value or "").strip()
        quote = (raw.source_quote or "").strip()
        qstart = qend = None

        if status == "missing":
            value, quote = "", ""
        else:
            if quote:
                found = find_quote(request_text, quote)
                if found:
                    qstart, qend = found
                else:
                    quote = ""
            if status == "confirmed" and qstart is None:
                # No verified quote: a guess must never appear as a fact.
                status = "unclear"
            if not quote:
                qstart = qend = None

        choices = [choice.model_dump() for choice in raw.choices] if status != "confirmed" else []
        question = raw.question
        if status == "confirmed":
            question = None
        elif not question:
            question = f"Could you confirm the details for \u201c{category}\u201d?"
        priority = raw.priority if 1 <= raw.priority <= 6 else 3
        points.append(
            {
                "category": category,
                "value": value,
                "status": status,
                "quote": quote,
                "quote_start": qstart,
                "quote_end": qend,
                "reason": (raw.reason or "").strip(),
                "priority": priority,
                "choices": choices,
                "question": question,
            }
        )

    merged, order = {}, []
    for point in points:
        key = re.sub(r"[^a-z0-9]+", " ", point["category"].lower()).strip()
        if key in merged:
            if _rank(point["status"]) > _rank(merged[key]["status"]):
                merged[key] = point
        else:
            merged[key] = point
            order.append(key)
    points = [merged[key] for key in order][: settings.MAX_POINTS]

    type_lookup = {name.lower(): name for name in PROJECT_TYPES}
    if requested_type in PROJECT_TYPES:
        project_type = requested_type
    else:
        project_type = type_lookup.get((reply.project_type or "").strip().lower(), "Other")

    overview = reply.overview.strip()
    if not overview_is_safe(overview, request_text):
        confirmed = [p for p in points if p["status"] == "confirmed"]
        names = []
        for point in confirmed:
            if point["value"] and point["value"].lower() != point["category"].lower():
                names.append(f"{point['category']} ({point['value']})")
            else:
                names.append(point["category"])
        if names:
            overview = f"A {project_type} project. Confirmed so far: " + "; ".join(names) + "."
        else:
            overview = f"A {project_type} request with no confirmed points yet."

    title = (user_title or "").strip()[:120] or (reply.project_title or "").strip()[:120] or "Untitled brief"
    return {"title": title, "project_type": project_type, "overview": overview[:700], "points": points}


def run_analysis(request_text: str, requested_type: str, user_title: str = ""):
    """Rules, then Gemini (or the demo sample), then cleaning. Returns (clean, findings)."""
    findings = rules.analyze(request_text)
    if settings.BRIEFREADY_DEMO_MODE:
        reply = demo.analyze(request_text)
    else:
        reply = gemini.request_analysis(request_text, requested_type, findings)
    clean = clean_reply(reply, request_text, requested_type, user_title)
    return clean, findings


def _write_analysis(brief: models.Brief, clean: dict, request_text: str):
    brief.project_type = clean["project_type"]
    brief.original_request = request_text
    brief.overview = clean["overview"]
    brief.save()

    for point in list(brief.points.all()):
        point.delete()

    created = []
    for index, data in enumerate(clean["points"]):
        created.append(
            models.Point.objects.create(
                brief=brief,
                category=data["category"],
                value=data["value"],
                status=data["status"],
                ai_status=data["status"],
                quote=data["quote"],
                quote_start=data["quote_start"],
                quote_end=data["quote_end"],
                reason=data["reason"],
                priority=data["priority"],
                choices=data["choices"],
                order=index + 1,
            )
        )
    question_texts = {point.id: data["question"] for point, data in zip(created, clean["points"])}
    questions.create_for_points(brief, created, question_texts)
    briefgen.sync_sections(brief, force=True)


def save_new_brief(owner_id: str, clean: dict, request_text: str, links=None) -> models.Brief:
    with transaction.atomic():
        brief = models.Brief.objects.create(
            owner_id=owner_id,
            title=clean["title"],
            project_type=clean["project_type"],
            original_request=request_text,
            overview=clean["overview"],
        )
        for url, note in links or []:
            models.ReferenceLink.objects.create(brief=brief, url=url, note=note)
        _write_analysis(brief, clean, request_text)
    return brief


def replace_analysis(brief: models.Brief, clean: dict, request_text: str) -> models.Brief:
    """Re-analysis keeps the old data until the new analysis has fully succeeded."""
    with transaction.atomic():
        models.ReferenceLink.objects.filter(brief=brief, point__isnull=False).update(point=None)
        brief.questions.all().delete()
        _write_analysis(brief, clean, request_text)
    return brief


def walkthrough_clean() -> dict:
    """The cleaned section 9 example. Used by tests and the README."""
    reply = demo.demo_reply()
    return clean_reply(reply, demo.DEMO_SAMPLE, "")
