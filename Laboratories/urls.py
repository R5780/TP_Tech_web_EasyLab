from django.urls import path
from . import views
from django.shortcuts import redirect


app_name = 'laboratories'

urlpatterns = [
    path('', views.lab_list, name='lab_list'),
    path('<int:lab_id>/', views.lab_detail, name='lab_detail'),
    path('search/', views.lab_search, name='lab_search'),
    
]
