from django.urls import path
from .views import (
    Scenario003LaunchView,
    Scenario003StatusView,
    Scenario003ValidateView,
    Scenario003TerminateView,
)

urlpatterns = [
    path("launch/", Scenario003LaunchView.as_view()),
    path("status/", Scenario003StatusView.as_view()),
    path("validate/", Scenario003ValidateView.as_view()),
    path("terminate/", Scenario003TerminateView.as_view()),
]