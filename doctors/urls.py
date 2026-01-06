from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', doctor_dashboard, name='doctor_dashboard'),
    path('availability/', availability_list, name='availability_list'),
    path('availability/add/', add_availability, name='add_availability'),
]
