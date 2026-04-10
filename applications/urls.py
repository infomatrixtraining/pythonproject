from django.urls import path
from . import views

urlpatterns = [
    path('apply/<int:job_pk>/', views.apply_job, name='apply_job'),
    path('', views.application_list, name='application_list'),
    path('<int:pk>/', views.application_detail, name='application_detail'),
    path('<int:pk>/status/', views.update_status, name='update_status'),
    path('<int:pk>/withdraw/', views.withdraw_application, name='withdraw_application'),
]
