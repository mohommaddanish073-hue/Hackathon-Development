"""Views for the CLARUS dashboard app.

Phase 5 adds only a protected placeholder page to verify authentication
and redirects. The full dashboard is built in Phase 6.
"""

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard_home(request):
    """Protected placeholder view for authenticated users."""
    return render(request, "dashboard/home.html")

