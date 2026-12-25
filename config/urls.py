"""
URL configuration for CLARUS (the root URL file).

How URL routing works:
1. Django receives a request, for example GET /accounts/login/.
2. Django checks the patterns in urlpatterns below, from top to bottom.
3. The first matching pattern calls a view.
4. "include()" hands the rest of the path to an app's own urls.py file.

Each app owns its own URLs, so this file stays small and easy to read.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    # Django admin (built-in).
    path("admin/", admin.site.urls),
    # Temporary foundation-check page. The real landing page arrives in Phase 4.
    path("", TemplateView.as_view(template_name="landing/home.html"), name="home"),
    # App-level URL modules. Routes are added in later phases.
    path("accounts/", include("accounts.urls")),
    path("projects/", include("projects.urls")),
    path("dashboard/", include("dashboard.urls")),
    path("analyzer/", include("analyzer.urls")),
]

# During development only, let Django serve uploaded media files.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
