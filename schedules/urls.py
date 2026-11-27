from django.urls import path
from . import views

urlpatterns = [
    path('schedule_checker', views.schedule_checker, name='schedule_checker'),
    path('route_performance_checker', views.route_performance_checker, name='route_performance_checker')
]