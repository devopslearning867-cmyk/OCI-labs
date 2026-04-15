from django.urls import path

from .views import AdminConfigLoginView, AdminConfigSettingsView

urlpatterns = [
    path("login/", AdminConfigLoginView.as_view(), name="admin-config-login"),
    path("settings/", AdminConfigSettingsView.as_view(), name="admin-config-settings"),
]