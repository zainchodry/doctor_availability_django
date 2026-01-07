from django.urls import path
from .views import *

urlpatterns = [
    path('doctors/', list_doctors, name='list_doctors'),
    path('book/<int:doctor_id>/', book_appointment, name='book_appointment'),
    path('my/', patient_appointments, name='patient_appointments'),
    path('cancel/<int:appt_id>/', cancel_appointment, name='cancel_appointment'),
    path('doctor/', doctor_appointments, name='doctor_appointments'),
    path('action/<int:appt_id>/<str:action>/', appointment_action, name='appointment_action'),
]
