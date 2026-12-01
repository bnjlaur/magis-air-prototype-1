from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login', auth_views.LoginView.as_view(template_name='schedules/login.html'), name='login'),
    path('logout', auth_views.LogoutView.as_view(), name='logout'),
    path('schedule_checker', views.schedule_checker, name='schedule_checker'),
    path('route_performance_checker', views.route_performance_checker, name='route_performance_checker'),
    path('booking_summary', views.booking_summary, name='booking_summary'),
]