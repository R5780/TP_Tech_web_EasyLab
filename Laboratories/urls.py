from django.urls import path
from . import views
from django.shortcuts import redirect
from .views import dashboard_redirect
from .views import edit_service, delete_service


app_name = 'laboratories'

urlpatterns = [
    path('', views.lab_list, name='lab_list'),
    path('<int:lab_id>/', views.lab_detail, name='lab_detail'),
    path('search/', views.lab_search, name='lab_search'),
    path("register-laboratory/", views.register_laboratory, name="register_laboratory"), 
    path("dashboard/", dashboard_redirect, name="dashboard_redirect"), path("laboratory-dashboard/", views.laboratory_dashboard, name="laboratory_dashboard"), 
    path("laboratory-dashboard/", views.laboratory_dashboard, name="laboratory_dashboard"), 
    path("edit-service/<int:pk>/", edit_service, name="edit_service"), path("delete-service/<int:pk>/", delete_service, name="delete_service"),
]
