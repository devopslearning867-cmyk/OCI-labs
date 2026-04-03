from django.urls import path
from .views import AuditOverviewView

urlpatterns = [
    path("overview/", AuditOverviewView.as_view(), name="audit-overview"),
]