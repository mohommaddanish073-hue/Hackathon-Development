from django.conf import settings

from briefs.services import demo


def app_context(request):
    return {
        "demo_mode": settings.BRIEFREADY_DEMO_MODE,
        "demo_sample": demo.DEMO_SAMPLE,
        "app_name": "BriefReady",
    }
