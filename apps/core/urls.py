from django.urls import path

from .views import SystemStatusView, TodayView, health_live, health_ready

urlpatterns = [
    path("", TodayView.as_view(), name="today"),
    path("system/", SystemStatusView.as_view(), name="system"),
    path("health/live/", health_live, name="health-live"),
    path("health/ready/", health_ready, name="health-ready"),
]
