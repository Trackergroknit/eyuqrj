# free signals: https://194-242-56-10.sslip.io/m/gh
from django.urls import path

from .views import HealthCheckView

urlpatterns = [path("health/", HealthCheckView.as_view(), name="health-check")]
