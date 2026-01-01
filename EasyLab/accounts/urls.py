from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('signup/',views.signup,name='signup'),
    path('logout/', views.custom_logout, name='logout'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('settings/change_password/',auth_views.PasswordChangeView.as_view(template_name='change_password.html'),name='password_change'),
    path('settings/change_password/done/',auth_views.PasswordChangeDoneView.as_view(template_name='change_password_done.html'),name='password_change_done'),
    path('my-account/', views.my_account, name='my_account'),
    path("edit/", views.edit_profile, name="edit_profile"), 
    path("profile/", views.profile, name="profile"),
    

]












#from django.contrib import admin
#from django.urls import path
#from django.urls import include
#from . import views
#from django.contrib.auth import views as auth_views
#from django.contrib.auth.views import LogoutView