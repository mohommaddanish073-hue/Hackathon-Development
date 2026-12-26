"""Question list helpers. Resolved points drop their question automatically."""
from django.db.models import Max

from briefs import models


def visible_questions(brief: models.Brief) -> list[models.Question]:
    points = list(brief.points.prefetch_related("proposals"))
    open_ids = {point.id for point in points if point.is_open}
    result = []
    for question in brief.questions.all():
        if question.is_custom or (question.point_id and question.point_id in open_ids):
            result.append(question)
    result.sort(key=lambda item: (item.order, item.id))
    return result


def create_for_points(brief: models.Brief, points, question_texts=None) -> list[models.Question]:
    brief.questions.all().delete()
    question_texts = question_texts or {}
    open_points = [p for p in points if p.is_open]
    open_points.sort(key=lambda p: (p.priority, p.order))
    created = []
    for index, point in enumerate(open_points):
        text = (question_texts.get(point.id) or "").strip()
        question = models.Question.objects.create(
            brief=brief,
            point=point,
            text=text or f"Could you confirm the details for \u201c{point.category}\u201d?",
            order=index + 1,
            is_custom=False,
        )
        created.append(question)
    return created


def ordered_open_points(brief: models.Brief) -> list:
    """Open points in question order (priority first, then any manual reordering)."""
    points = list(brief.points.prefetch_related("proposals"))
    open_by_id = {point.id: point for point in points if point.is_open}
    ordered, seen = [], set()
    for question in visible_questions(brief):
        if question.point_id in open_by_id and question.point_id not in seen:
            ordered.append(open_by_id[question.point_id])
            seen.add(question.point_id)
    for point in points:
        if point.id in open_by_id and point.id not in seen:
            ordered.append(point)
            seen.add(point.id)
    return ordered


def next_order(brief: models.Brief) -> int:
    current = brief.questions.aggregate(value=Max("order"))["value"] or 0
    return current + 1


def plain_question(brief: models.Brief, point) -> str:
    """Suggested question shown on the clarification screen."""
    question = point.questions.first()
    if question and question.text:
        return question.text
    if point.status == models.Point.STATUS_MISSING:
        if point.category.lower().startswith("deadline"):
            return "By what date do you need it finished?"
        return f"The request does not mention {point.category.lower()}. Could you tell me about it?"
    return f"Could you confirm the details for \u201c{point.category}\u201d?"
