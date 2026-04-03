from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.auth_app.urls")),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/labs/", include("apps.labs.urls")),
    path("api/audits/", include("apps.audits.urls")),
    path("api/scenarios/003/", include("scenarios.scenario_003.urls")),
]