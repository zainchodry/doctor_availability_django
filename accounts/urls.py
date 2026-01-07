from django.urls import path
from . views import *
from django.contrib.auth import views as auth_views
from . forms import LoginForm

urlpatterns = [
    path('', RegisterView.as_view(), name='register'),
    path('login/', auth_views.LoginView.as_view(authentication_form=LoginForm, template_name='login.html'), name='login'),
    path('logout/', logout, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', profile_edit, name='profile_edit'),
    path('dashboard/', dashboard, name='dashboard')
]
