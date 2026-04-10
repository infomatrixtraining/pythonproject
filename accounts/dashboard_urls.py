from django.urls import path
from . import dashboard_views

urlpatterns = [
    path('', dashboard_views.dashboard_redirect, name='dashboard'),
    path('candidate/', dashboard_views.candidate_dashboard, name='candidate_dashboard'),
    path('company/', dashboard_views.company_dashboard, name='company_dashboard'),
    path('admin/', dashboard_views.admin_dashboard, name='admin_dashboard'),
    path('admin/users/', dashboard_views.admin_users, name='admin_users'),
    path('admin/users/<int:user_id>/toggle/', dashboard_views.toggle_user, name='toggle_user'),
    path('admin/users/<int:user_id>/delete/', dashboard_views.delete_user, name='delete_user'),
]
