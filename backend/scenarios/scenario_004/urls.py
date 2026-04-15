from django.urls import path
from .views import Scenario004CreateView

urlpatterns = [
    path("create/", Scenario004CreateView.as_view()),
]