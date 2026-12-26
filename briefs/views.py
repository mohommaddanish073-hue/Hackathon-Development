"""Views for BriefReady. Views stay thin; logic lives in briefs.services."""
import json
import logging
import time
import uuid

from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST

from briefs import forms, models
from briefs.services import analysis, briefgen, demo, export, gemini, questions, rules, scoring

logger = logging.getLogger("briefs")


# --- Helpers -----------------------------------------------------------------
def _get_owner_id(request) -> str:
    owner = request.session.get("briefready_owner")
    if not owner:
        owner = uuid.uuid4().hex
        request.session["briefready_owner"] = owner
    return owner


def _owned_brief(request, brief_id) -> models.Brief:
    owner = _get_owner_id(request)
    brief = models.Brief.objects.filter(pk=brief_id, owner_id=owner).first()
    if brief is None:
        raise Http404("Brief not found")
    return brief


def _owned_point(brief, point_id) -> models.Point:
    point = brief.points.filter(pk=point_id).first()
    if point is None:
        raise Http404("Point not found")
    return point


def _json_error(message: str, status: int = 400, fields=None, code: str = ""):
    return JsonResponse({"ok": False, "message": message, "fields": fields or {}, "code": code}, status=status)


def _payload(request):
    """Return a dict for JSON or form bodies, or None when JSON is malformed."""
    content_type = request.content_type or ""
    if "application/json" in content_type:
        try:
            data = json.loads(request.body.decode("utf-8") or "{}")
        except Exception:  # noqa: BLE001 - malformed JSON from the client
            return None
        return data if isinstance(data, dict) else None
    return {key: request.POST.get(key, "") for key in request.POST.keys()}


def _allow_analysis(request, owner: str) -> bool:
    session_key = f"br:analysis:session:{owner}"
    cache.add(session_key, 0, None)
    try:
        session_count = cache.incr(session_key)
    except ValueError:
        cache.set(session_key, 1, None)
        session_count = 1
    ip = request.META.get("REMOTE_ADDR") or "unknown"
    ip_key = f"br:analysis:ip:{ip}:{int(time.time() // 3600)}"
    cache.add(ip_key, 0, 3700)
    try:
        ip_count = cache.incr(ip_key)
    except ValueError:
        cache.set(ip_key, 1, 3700)
        ip_count = 1
    return (
        session_count <= settings.ANALYSIS_LIMIT_PER_SESSION
        and ip_count <= settings.ANALYSIS_LIMIT_PER_IP_HOUR
    )


def _record(point, *, old_value, new_value, old_status, new_status, actor):
    models.Change.objects.create(
        point=point,
        old_value=old_value or "",
        new_value=new_value or "",
        old_status=old_status or "",
        new_status=new_status or "",
        actor=actor,
    )


def _after_change(brief: models.Brief):
    briefgen.sync_sections(brief)
    brief.save(update_fields=["updated_at"])


def _brief_row(brief) -> dict:
    points = list(brief.points.all())
    score = scoring.compute_score(points)
    open_count = sum(1 for point in points if point.is_open)
    return {
        "brief": brief,
        "id": brief.id,
        "title": brief.title,
        "state": brief.state_label,
        "state_key": brief.state,
        "date": brief.created_at,
        "percent": score["percent"],
        "band": score["band"],
        "open": open_count,
        "points": len(points),
    }


# --- Public and list pages ---------------------------------------------------
def landing(request):
    return render(request, "landing.html")


@ensure_csrf_cookie
def dashboard(request):
    owner = _get_owner_id(request)
    briefs = list(
        models.Brief.objects.filter(owner_id=owner).prefetch_related("points__proposals")
    )
    rows = [_brief_row(brief) for brief in briefs]
    return render(
        request,
        "dashboard.html",
        {"briefs": rows[:5], "total": len(rows), "has_briefs": bool(rows)},
    )


@ensure_csrf_cookie
def my_briefs(request):
    owner = _get_owner_id(request)
    query = (request.GET.get("q") or "").strip()[:120]
    briefs = models.Brief.objects.filter(owner_id=owner).prefetch_related("points__proposals")
    if query:
        briefs = briefs.filter(title__icontains=query)
    rows = [_brief_row(brief) for brief in briefs]
    return render(request, "my_briefs.html", {"briefs": rows, "query": query})


def help_page(request):
    return render(request, "help.html", {"vague_words": rules.VAGUE_WORDS})


# --- New brief ---------------------------------------------------------------
def _link_rows(urls, notes):
    urls = list(urls) or [""]
    notes = list(notes)
    while len(notes) < len(urls):
        notes.append("")
    rows = [{"url": urls[i].strip(), "note": (notes[i] or "").strip()} for i in range(len(urls))]
    if not rows:
        rows = [{"url": "", "note": ""}]
    return rows[: settings.MAX_REFERENCE_LINKS + 3]


def new_brief(request):
    if request.method == "POST":
        form = forms.NewBriefForm(request.POST)
        urls = request.POST.getlist("link_url")
        notes = request.POST.getlist("link_note")
        links, link_errors = forms.validate_links(urls, notes)
        context = {
            "form": form,
            "link_rows": _link_rows(urls, notes),
            "link_errors": link_errors,
            "max_links": settings.MAX_REFERENCE_LINKS,
        }
        if not form.is_valid() or link_errors:
            return render(request, "new_brief.html", context)

        owner = _get_owner_id(request)
        request_text = form.cleaned_data["request_text"]
        if not _allow_analysis(request, owner):
            context["limit_error"] = "The analysis limit is reached. Try again later."
            return render(request, "new_brief.html", context)

        try:
            clean, findings = analysis.run_analysis(
                request_text, form.cleaned_data["project_type"], form.cleaned_data["title"]
            )
        except (gemini.AnalysisError, demo.DemoScopeError) as exc:
            context["analysis_error"] = exc.user_message
            context["error_code"] = exc.code
            context["findings"] = rules.analyze(request_text)
            return render(request, "new_brief.html", context)

        brief = analysis.save_new_brief(owner, clean, request_text, links)
        return redirect("briefs:review", brief_id=brief.id)

    form = forms.NewBriefForm()
    return render(
        request,
        "new_brief.html",
        {"form": form, "link_rows": [{"url": "", "note": ""}], "max_links": settings.MAX_REFERENCE_LINKS},
    )


# --- Review ------------------------------------------------------------------
def _point_row(point) -> dict:
    proposals = list(point.proposals.all())
    verified = point.quote_verified
    return {
        "id": point.id,
        "name": point.display_name,
        "category": point.category,
        "value": point.confirmed_value,
        "status": point.status,
        "key": point.effective_key,
        "label": point.effective_label,
        "is_open": point.is_open,
        "quote": point.quote if verified else "",
        "quote_start": point.quote_start if verified else None,
        "quote_end": point.quote_end if verified else None,
        "reason": point.reason,
        "answer": point.answer,
        "answer_source": point.answer_source,
        "answer_at": point.answer_at,
        "pending": [proposal for proposal in proposals if not proposal.agreed],
        "agreed": [proposal for proposal in proposals if proposal.agreed],
        "changes": list(point.changes.all())[:10],
        "choices": point.choices,
    }


def _review_context(brief: models.Brief) -> dict:
    points = list(brief.points.prefetch_related("proposals", "changes", "questions"))
    score = scoring.compute_score(points)
    segments = analysis.highlight_segments(brief.original_request, points)
    visible = questions.visible_questions(brief)
    groups = {"confirmed": [], "unclear": [], "missing": [], "na": []}
    for point in points:
        row = _point_row(point)
        bucket = point.status if point.status in groups else "unclear"
        groups[bucket].append(row)
    counts = {
        "all": len(points),
        "confirmed": len(groups["confirmed"]),
        "unclear": len(groups["unclear"]),
        "missing": len(groups["missing"]),
        "na": len(groups["na"]),
    }
    question_rows = [
        {"id": q.id, "text": q.text, "is_custom": q.is_custom, "point_id": q.point_id} for q in visible
    ]
    return {
        "brief": brief,
        "score": score,
        "segments": segments,
        "groups": groups,
        "counts": counts,
        "questions": question_rows,
        "question_texts": [q.text for q in visible],
        "open_count": counts["unclear"] + counts["missing"],
        "first_question": question_rows[0]["id"] if question_rows else None,
        "first_pending_point": next(
            (row["id"] for bucket in ("unclear", "missing") for row in groups[bucket]), None
        ),
    }


def _review_payload(request, brief: models.Brief, toast: str = "") -> JsonResponse:
    context = _review_context(brief)
    return JsonResponse(
        {
            "ok": True,
            "left_html": render_to_string("partials/review_left.html", context, request=request),
            "right_html": render_to_string("partials/review_right.html", context, request=request),
            "toast": toast,
        }
    )


@ensure_csrf_cookie
def review(request, brief_id):
    brief = _owned_brief(request, brief_id)
    return render(request, "review.html", _review_context(brief))


# --- Point actions -----------------------------------------------------------
@require_POST
def add_point(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    category = " ".join(str(data.get("category") or "").split())[:90]
    value = " ".join(str(data.get("value") or "").split())[:600]
    if not category:
        return _json_error("Add a point name first.", fields={"category": "Required."})
    with transaction.atomic():
        last = brief.points.order_by("-order").first()
        order = (last.order if last else 0) + 1
        point = models.Point.objects.create(
            brief=brief,
            category=category,
            value=value,
            status=models.Point.STATUS_UNCLEAR,
            ai_status=models.Point.STATUS_UNCLEAR,
            reason="You added this point. It stays unclear until the client agrees.",
            priority=3,
            order=order,
        )
        models.Question.objects.create(
            brief=brief,
            point=point,
            text=f"Could you confirm the details for \u201c{category}\u201d?",
            order=questions.next_order(brief),
            is_custom=False,
        )
        _record(
            point,
            old_value="",
            new_value=point.display_name,
            old_status="",
            new_status=point.effective_label,
            actor="user",
        )
    _after_change(brief)
    return _review_payload(request, brief, "Point added")


@require_POST
def update_point(request, brief_id, point_id):
    brief = _owned_brief(request, brief_id)
    point = _owned_point(brief, point_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    category = " ".join(str(data.get("category") or "").split())[:90]
    value = " ".join(str(data.get("value") or "").split())[:600]
    if not category:
        return _json_error("Add a point name first.", fields={"category": "Required."})
    confirmed = bool(data.get("confirmed"))
    changed = category != point.category or value != point.value
    if not changed and not (confirmed and point.status != models.Point.STATUS_CONFIRMED):
        return _review_payload(request, brief)

    old_value = point.display_name
    old_status = point.effective_label
    now = timezone.now()
    with transaction.atomic():
        point.category = category
        point.value = value
        if confirmed:
            point.quote = ""
            point.quote_start = None
            point.quote_end = None
            point.answer = value or category
            point.answer_source = models.Point.SOURCE_CLIENT
            point.answer_at = now
            point.status = models.Point.STATUS_CONFIRMED
            actor = models.Point.SOURCE_CLIENT
        else:
            point.quote = ""
            point.quote_start = None
            point.quote_end = None
            point.answer = ""
            point.answer_source = ""
            point.answer_at = None
            point.status = models.Point.STATUS_UNCLEAR
            actor = models.Point.SOURCE_USER
        point.save()
        _record(
            point,
            old_value=old_value,
            new_value=point.display_name,
            old_status=old_status,
            new_status=point.effective_label,
            actor=actor,
        )
    _after_change(brief)
    return _review_payload(request, brief, "Point updated")


def _choice_label(point, choice: str) -> str:
    choice = (choice or "").strip()
    if not choice:
        return ""
    if choice.isdigit():
        index = int(choice)
        if 0 <= index < len(point.choices or []):
            return (point.choices[index].get("label") or "").strip()
        return ""
    for item in point.choices or []:
        if (item.get("label") or "").strip().lower() == choice.lower():
            return (item.get("label") or "").strip()
    return ""


def _apply_answer(brief, point, text: str, mode: str):
    old_status = point.effective_label
    old_value = point.answer or ""
    now = timezone.now()
    with transaction.atomic():
        if mode == "client":
            point.answer = text
            point.answer_source = models.Point.SOURCE_CLIENT
            point.answer_at = now
            point.status = models.Point.STATUS_CONFIRMED
            point.save()
            _record(
                point,
                old_value=old_value,
                new_value=text,
                old_status=old_status,
                new_status=point.effective_label,
                actor=models.Point.SOURCE_CLIENT,
            )
            return
        # A suggestion stays a proposal: it never raises the score by itself.
        if point.answer_source == models.Point.SOURCE_CLIENT:
            point.answer = ""
            point.answer_source = ""
            point.answer_at = None
            point.restore_status()
            point.save()
        models.Proposal.objects.create(point=point, text=text, agreed=False)
        _record(
            point,
            old_value=old_value,
            new_value=text,
            old_status=old_status,
            new_status=point.effective_label,
            actor=models.Point.SOURCE_USER,
        )


def _next_open_point(brief, point):
    """The next open point in question order after the current one, or None."""
    ordered = questions.ordered_open_points(brief)
    for candidate in ordered:
        if candidate.order > point.order:
            return candidate
    return None


@require_POST
def answer_point(request, brief_id, point_id):
    brief = _owned_brief(request, brief_id)
    point = _owned_point(brief, point_id)
    is_json = "application/json" in (request.content_type or "")
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")

    if not is_json:
        choice = str(data.get("choice") or "").strip()
        own = str(data.get("answer_text") or "").strip()
        mode = str(data.get("mode") or "").strip()
        text = own or _choice_label(point, choice)
        error = None
        if not text:
            error = "Choose a card or type your own answer."
        elif len(text) > 600:
            error = "Keep the answer under 600 characters."
        elif mode not in ("client", "user"):
            error = "Tell us who gave this answer: the client or your suggestion."
        if error:
            request.session["clarify_error"] = {
                "point": str(point.id),
                "message": error,
                "answer": own,
                "choice": choice,
                "mode": mode,
            }
            base = reverse("briefs:clarify", args=[brief.id])
            return redirect(f"{base}?point={point.id}")
        _apply_answer(brief, point, text, mode)
        _after_change(brief)
        nxt = _next_open_point(brief, point)
        base = reverse("briefs:clarify", args=[brief.id])
        return redirect(f"{base}?point={nxt.id}" if nxt else base)

    action = str(data.get("action") or "save")
    if action == "remove":
        old_status = point.effective_label
        old_value = point.answer or ""
        with transaction.atomic():
            point.answer = ""
            point.answer_source = ""
            point.answer_at = None
            point.restore_status()
            point.save()
            _record(
                point,
                old_value=old_value,
                new_value="",
                old_status=old_status,
                new_status=point.effective_label,
                actor=models.Point.SOURCE_USER,
            )
        _after_change(brief)
        return _review_payload(request, brief, "Answer removed")

    choice = str(data.get("choice") or "").strip()
    own = str(data.get("answer_text") or "").strip()
    mode = str(data.get("mode") or "").strip()
    text = own or _choice_label(point, choice)
    if not text:
        return _json_error("Choose a card or type your own answer.")
    if len(text) > 600:
        return _json_error("Keep the answer under 600 characters.")
    if mode not in ("client", "user"):
        return _json_error("Tell us who gave this answer: the client or your suggestion.")
    _apply_answer(brief, point, text, mode)
    _after_change(brief)
    return _review_payload(request, brief, "Answer saved")


@require_POST
def propose(request, brief_id, point_id):
    brief = _owned_brief(request, brief_id)
    point = _owned_point(brief, point_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    action = str(data.get("action") or "add")

    if action == "add":
        text = " ".join(str(data.get("text") or "").split())[:600]
        if not text:
            return _json_error("Type your suggestion first.")
        old_status = point.effective_label
        with transaction.atomic():
            models.Proposal.objects.create(point=point, text=text, agreed=False)
            _record(
                point,
                old_value="",
                new_value=text,
                old_status=old_status,
                new_status=point.effective_label,
                actor=models.Point.SOURCE_USER,
            )
        _after_change(brief)
        return _review_payload(request, brief, "Suggestion saved")

    if action == "remove":
        proposal = point.proposals.filter(pk=data.get("proposal_id")).first() if data.get("proposal_id") else None
        if proposal is None:
            return _json_error("Proposal not found.", 404)
        old_status = point.effective_label
        text = proposal.text
        with transaction.atomic():
            was_agreed = proposal.agreed
            proposal.delete()
            if was_agreed:
                if point.answer == text and point.answer_source == models.Point.SOURCE_CLIENT:
                    point.answer = ""
                    point.answer_source = ""
                    point.answer_at = None
                point.restore_status()
                point.save()
            _record(
                point,
                old_value=text,
                new_value="",
                old_status=old_status,
                new_status=point.effective_label,
                actor=models.Point.SOURCE_USER,
            )
        _after_change(brief)
        return _review_payload(request, brief, "Proposal removed")
    return _json_error("Unknown action.")


@require_POST
def agree(request, brief_id, point_id):
    brief = _owned_brief(request, brief_id)
    point = _owned_point(brief, point_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    action = str(data.get("action") or "agree")
    proposal = point.proposals.filter(pk=data.get("proposal_id")).first() if data.get("proposal_id") else None
    if proposal is None:
        return _json_error("Proposal not found.", 404)

    old_status = point.effective_label
    now = timezone.now()
    with transaction.atomic():
        if action == "agree":
            proposal.agreed = True
            proposal.agreed_at = now
            proposal.save()
            point.answer = proposal.text
            point.answer_source = models.Point.SOURCE_CLIENT
            point.answer_at = now
            point.status = models.Point.STATUS_CONFIRMED
            point.save()
            _record(
                point,
                old_value="",
                new_value=proposal.text,
                old_status=old_status,
                new_status=point.effective_label,
                actor=models.Point.SOURCE_CLIENT,
            )
            toast = "Client agreement recorded"
        else:
            proposal.agreed = False
            proposal.agreed_at = None
            proposal.save()
            if point.answer == proposal.text and point.answer_source == models.Point.SOURCE_CLIENT:
                point.answer = ""
                point.answer_source = ""
                point.answer_at = None
            point.restore_status()
            point.save()
            _record(
                point,
                old_value=proposal.text,
                new_value="",
                old_status=old_status,
                new_status=point.effective_label,
                actor=models.Point.SOURCE_USER,
            )
            toast = "Agreement removed"
    _after_change(brief)
    return _review_payload(request, brief, toast)


@require_POST
def not_applicable(request, brief_id, point_id):
    brief = _owned_brief(request, brief_id)
    point = _owned_point(brief, point_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    action = str(data.get("action") or "set")
    old_status = point.effective_label
    with transaction.atomic():
        if action == "undo":
            point.restore_status()
        else:
            point.status = models.Point.STATUS_NA
        point.save()
        _record(
            point,
            old_value=point.display_name,
            new_value=point.display_name,
            old_status=old_status,
            new_status=point.effective_label,
            actor=models.Point.SOURCE_USER,
        )
    _after_change(brief)
    return _review_payload(request, brief, "Point restored" if action == "undo" else "Marked not applicable")


@require_POST
def delete_point(request, brief_id, point_id):
    brief = _owned_brief(request, brief_id)
    point = _owned_point(brief, point_id)
    point.delete()
    _after_change(brief)
    return _review_payload(request, brief, "Point removed")


# --- Questions and links -----------------------------------------------------
@require_POST
def questions_view(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    action = str(data.get("action") or "add")

    if action == "add":
        text = " ".join(str(data.get("text") or "").split())[:320]
        if not text:
            return _json_error("Type a question first.")
        with transaction.atomic():
            models.Question.objects.create(
                brief=brief, point=None, text=text, order=questions.next_order(brief), is_custom=True
            )
        _after_change(brief)
        return _review_payload(request, brief, "Question added")

    question = brief.questions.filter(pk=data.get("id")).first() if data.get("id") else None
    if question is None:
        return _json_error("Question not found.", 404)

    if action == "update":
        text = " ".join(str(data.get("text") or "").split())[:320]
        if not text:
            return _json_error("The question cannot be empty.")
        question.text = text
        question.save(update_fields=["text"])
        _after_change(brief)
        return _review_payload(request, brief, "Question updated")

    if action == "move":
        visible = questions.visible_questions(brief)
        ids = [item.id for item in visible]
        if question.id in ids:
            index = ids.index(question.id)
            swap = index - 1 if data.get("direction") == "up" else index + 1
            if 0 <= swap < len(visible):
                visible[index], visible[swap] = visible[swap], visible[index]
            for position, item in enumerate(visible, start=1):
                models.Question.objects.filter(pk=item.id).update(order=position)
        _after_change(brief)
        return _review_payload(request, brief)

    if action == "delete":
        question.delete()
        _after_change(brief)
        return _review_payload(request, brief, "Question removed")
    return _json_error("Unknown action.")


@require_POST
def links_view(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    url = str(data.get("url") or "").strip()
    note = " ".join(str(data.get("note") or "").split())[:240]
    if not forms.is_valid_http_url(url):
        return _json_error(
            "Add a full link that starts with http:// or https://.", fields={"url": "Not a valid link."}
        )
    if brief.links.count() >= settings.MAX_REFERENCE_LINKS:
        return _json_error(f"Add up to {settings.MAX_REFERENCE_LINKS} reference links.")
    point = None
    if data.get("point_id"):
        point = brief.points.filter(pk=data.get("point_id")).first()
        if point is None:
            return _json_error("Point not found.", 404)
    models.ReferenceLink.objects.create(brief=brief, point=point, url=url, note=note)
    _after_change(brief)
    if data.get("from") == "clarify" and point is not None:
        links = [link for link in brief.links.all() if link.point_id == point.id or link.point_id is None]
        html = render_to_string(
            "partials/clarify_links.html", {"links": links, "point_id": str(point.id)}, request=request
        )
        return JsonResponse({"ok": True, "message": "Reference link added", "html": html})
    return _review_payload(request, brief, "Reference link added")


# --- Brief actions -----------------------------------------------------------
@require_POST
def reanalyze(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    text = str(data.get("request") or "").strip()
    if len(text) < 10:
        return _json_error("The request needs at least 10 characters. Your old points are kept.")
    if len(text) > 5000:
        return _json_error("Keep the request under 5,000 characters. Your old points are kept.")
    if not _allow_analysis(request, brief.owner_id):
        return _json_error("The analysis limit is reached. Try again later.", 429, code="rate_limit")
    try:
        clean, _findings = analysis.run_analysis(text, brief.project_type)
    except demo.DemoScopeError as exc:
        return _json_error(exc.user_message, 502, code=exc.code)
    except gemini.AnalysisError as exc:
        return _json_error(exc.user_message, 502, code=exc.code)
    analysis.replace_analysis(brief, clean, text)
    return _review_payload(request, brief, "Request updated and analysed")


@require_POST
def save_brief(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    action = str(data.get("action") or "")

    if action == "use_latest":
        key = str(data.get("key") or "")
        section = brief.sections.filter(key=key).first()
        if section is None or section.is_custom:
            return _json_error("Section not found.", 404)
        briefgen.use_latest(brief, key)
        section.refresh_from_db()
        html = render_to_string(
            "partials/editor_section.html", {"section": _section_ctx(section), "brief": brief}, request=request
        )
        return JsonResponse({"ok": True, "message": "Section updated from the review", "section_html": html})

    sections = data.get("sections")
    if sections is not None:
        if not isinstance(sections, list):
            return _json_error("Bad request.")
        briefgen.save_sections(brief, sections[:60])
    brief.state = models.Brief.STATE_SAVED if data.get("state", "saved") == "saved" else models.Brief.STATE_DRAFT
    brief.save()
    return JsonResponse({"ok": True, "message": "Saved", "state": brief.state_label})


@require_POST
def rename_brief(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    title = " ".join(str(data.get("title") or "").split())
    if not title:
        return _json_error("Type a title first.")
    if len(title) > 120:
        return _json_error("Keep the title under 120 characters.")
    brief.title = title
    brief.save(update_fields=["title", "updated_at"])
    return JsonResponse({"ok": True, "message": "Brief renamed", "title": title})


@require_POST
def duplicate_brief(request, brief_id):
    brief = _owned_brief(request, brief_id)
    with transaction.atomic():
        copy = models.Brief.objects.create(
            owner_id=brief.owner_id,
            title=f"Copy of {brief.title}"[:160],
            project_type=brief.project_type,
            original_request=brief.original_request,
            overview=brief.overview,
            state=brief.state,
        )
        point_map = {}
        for point in brief.points.all():
            new_point = models.Point.objects.create(
                brief=copy,
                category=point.category,
                value=point.value,
                status=point.status,
                ai_status=point.ai_status,
                quote=point.quote,
                quote_start=point.quote_start,
                quote_end=point.quote_end,
                reason=point.reason,
                priority=point.priority,
                choices=point.choices,
                answer=point.answer,
                answer_source=point.answer_source,
                answer_at=point.answer_at,
                order=point.order,
            )
            point_map[point.id] = new_point
            for proposal in point.proposals.all():
                models.Proposal.objects.create(
                    point=new_point, text=proposal.text, agreed=proposal.agreed, agreed_at=proposal.agreed_at
                )
            for change in point.changes.all():
                models.Change.objects.create(
                    point=new_point,
                    old_value=change.old_value,
                    new_value=change.new_value,
                    old_status=change.old_status,
                    new_status=change.new_status,
                    actor=change.actor,
                )
        for question in brief.questions.all():
            models.Question.objects.create(
                brief=copy,
                point=point_map.get(question.point_id) if question.point_id else None,
                text=question.text,
                order=question.order,
                is_custom=question.is_custom,
            )
        for link in brief.links.all():
            models.ReferenceLink.objects.create(
                brief=copy,
                point=point_map.get(link.point_id) if link.point_id else None,
                url=link.url,
                note=link.note,
            )
        for section in brief.sections.all():
            models.Section.objects.create(
                brief=copy,
                key=section.key,
                title=section.title,
                content=section.content,
                auto_content=section.auto_content,
                is_edited=section.is_edited,
                review_changed=section.review_changed,
                order=section.order,
            )
    return JsonResponse(
        {"ok": True, "message": "Brief duplicated", "redirect": reverse("briefs:my_briefs")}
    )


@require_POST
def delete_brief(request, brief_id):
    brief = _owned_brief(request, brief_id)
    brief.delete()
    return JsonResponse({"ok": True, "message": "Deleted", "redirect": reverse("briefs:my_briefs")})


@require_POST
def export_pdf(request, brief_id):
    brief = _owned_brief(request, brief_id)
    data = _payload(request)
    if data is None:
        return _json_error("Bad request.")
    points = list(brief.points.prefetch_related("proposals"))
    try:
        pdf_bytes, filename = export.render_brief_pdf(
            brief, data.get("sections"), score=scoring.compute_score(points)
        )
    except Exception:  # noqa: BLE001 - never show a stack trace to the user
        logger.exception("PDF export failed")
        return _json_error("The PDF could not be created. Try again.", 500)
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    response["Cache-Control"] = "no-store"
    return response


# --- Clarification -----------------------------------------------------------
@ensure_csrf_cookie
def clarify(request, brief_id):
    brief = _owned_brief(request, brief_id)
    points = list(brief.points.prefetch_related("proposals", "links"))
    open_points = questions.ordered_open_points(brief)
    message = None
    draft = {"answer": "", "choice": "", "mode": ""}
    error = request.session.pop("clarify_error", None)
    if error and error.get("point") == str(request.GET.get("point") or ""):
        message = error.get("message")
        draft = {
            "answer": error.get("answer", ""),
            "choice": error.get("choice", ""),
            "mode": error.get("mode", ""),
        }

    done = request.GET.get("done") == "1"
    current = None
    if not done:
        point_id = request.GET.get("point")
        if point_id:
            current = next((point for point in open_points if str(point.id) == point_id), None)
        if current is None and open_points:
            current = open_points[0]

    if current is None:
        return render(
            request,
            "clarify.html",
            {
                "brief": brief,
                "summary": True,
                "open_points": [_point_row(point) for point in open_points],
                "score": scoring.compute_score(points),
            },
        )

    index = open_points.index(current)
    choices = []
    for position, choice in enumerate(current.choices or []):
        choices.append(
            {
                "index": position,
                "label": choice.get("label") or "",
                "description": choice.get("description") or "",
                "effect": choice.get("effect") or "",
            }
        )
    links = [link for link in brief.links.all() if link.point_id == current.id or link.point_id is None]
    context = {
        "brief": brief,
        "summary": False,
        "point": current,
        "point_label": current.effective_label,
        "open_points": [_point_row(point) for point in open_points],
        "position": index + 1,
        "total": len(open_points),
        "progress_pct": round(100 * (index + 1) / len(open_points)),
        "prev_point": open_points[index - 1] if index > 0 else None,
        "next_point": open_points[index + 1] if index < len(open_points) - 1 else None,
        "question_text": questions.plain_question(brief, current),
        "choices": choices,
        "links": links,
        "draft": draft,
        "error_message": message,
        "max_links": settings.MAX_REFERENCE_LINKS,
    }
    return render(request, "clarify.html", context)


# --- Editor ------------------------------------------------------------------
def _section_ctx(section: models.Section) -> dict:
    items = []
    for item in section.items:
        if isinstance(item, dict):
            items.append({"text": item.get("text") or "", "done_when": item.get("done_when") or ""})
        elif item:
            items.append({"text": str(item), "done_when": ""})
    return {
        "key": section.key,
        "title": section.title,
        "items": items,
        "is_edited": section.is_edited,
        "review_changed": section.review_changed,
        "is_custom": section.is_custom,
    }


@ensure_csrf_cookie
def editor(request, brief_id):
    brief = _owned_brief(request, brief_id)
    sections = [_section_ctx(section) for section in brief.sections.all()]
    visible = questions.visible_questions(brief)
    return render(
        request,
        "editor.html",
        {
            "brief": brief,
            "sections": sections,
            "question_texts": [question.text for question in visible],
        },
    )
