from django.urls import path
from .views import employees_list
from .dashboard import dashboard_stats

urlpatterns = [
    path("employees/", employees_list),
    path("dashboard/", dashboard_stats),
]
