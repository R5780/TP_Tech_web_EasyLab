from django.urls import path
from . import views

app_name = "appointments"

urlpatterns = [
    path("book/", views.book_appointment, name="book_appointment"),
    path("my/", views.my_appointments, name="my_appointments"),
    path("lab/", views.lab_appointments, name="lab_appointments"),
]
