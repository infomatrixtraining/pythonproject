from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/candidate/', views.register_candidate, name='register_candidate'),
    path('register/company/', views.register_company, name='register_company'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
]
