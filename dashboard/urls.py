from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('awareness/', views.awareness_view, name='awareness'),
    path('resources/', views.resources_view, name='resources'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    
    path('survey/', views.survey_view, name='survey'),
]