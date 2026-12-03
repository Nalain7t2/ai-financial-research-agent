from django.urls import path
from .views import FinancialAgentView

urlpatterns = [
    path("run/", FinancialAgentView.as_view(), name="run_agent"),
]