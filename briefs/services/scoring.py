"""Requirement score. Plain functions, testable without Django views."""
from decimal import ROUND_HALF_UP, Decimal


def round_half_up(value: Decimal) -> int:
    return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def point_weight(point) -> Decimal | None:
    """Return the score weight of one point, or None when excluded."""
    status = point.status
    if status == "na":
        return None
    if status == "confirmed":
        return Decimal("1")
    if status == "unclear":
        return Decimal("0.5")
    # Missing stays 0 even when the user added a proposal.
    return Decimal("0")


def band_for(percent: int) -> str:
    if percent < 50:
        return "Low"
    if percent < 75:
        return "Fair"
    return "Good"


def compute_score(points) -> dict:
    earned = Decimal("0")
    applicable = 0
    counts = {"confirmed": 0, "unclear": 0, "missing": 0, "na": 0}
    for point in points:
        weight = point_weight(point)
        if weight is None:
            counts["na"] += 1
            continue
        applicable += 1
        earned += weight
        counts[point.status] = counts.get(point.status, 0) + 1

    result = {
        "earned": float(earned),
        "applicable": applicable,
        "counts": counts,
        "percent": None,
        "band": "Not rated",
        "score": None,
    }
    if applicable == 0:
        return result
    raw = Decimal("100") * earned / Decimal(applicable)
    percent = round_half_up(raw)
    result["percent"] = percent
    result["band"] = band_for(percent)
    result["score"] = percent
    return result
