from django.urls import path
from .views import LabListView, StartLabView, SubmitLabView, TerminateLabView, LabStatusView

urlpatterns = [
    path("", LabListView.as_view(), name="lab-list"),
    path("<slug:slug>/start/", StartLabView.as_view(), name="lab-start"),
    path("<slug:slug>/submit/", SubmitLabView.as_view(), name="lab-submit"),
    path("<slug:slug>/terminate/", TerminateLabView.as_view(), name="lab-terminate"),
    path("<slug:slug>/status/", LabStatusView.as_view(), name="lab-status"),
]