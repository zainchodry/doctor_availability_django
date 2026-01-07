from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Appointment
from .forms import AppointmentForm
from doctors.models import Availability
from django.contrib.auth.models import User

def is_patient(user):
    return user.profile.role == "patient"

def is_doctor(user):
    return user.profile.role == "doctor"


@login_required
def list_doctors(request):
    """List all doctors for patients to browse and select"""
    if not is_patient(request.user):
        return redirect('dashboard')
    
    doctors = User.objects.filter(profile__role='doctor')
    return render(request, 'doctor_list.html', {
        'doctors': doctors
    })


@login_required
def book_appointment(request, doctor_id):
    if not is_patient(request.user):
        return redirect('dashboard')

    doctor = get_object_or_404(User, id=doctor_id, profile__role='doctor')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.patient = request.user
            appt.doctor = doctor
            appt.save()
            return redirect('patient_appointments')
    else:
        form = AppointmentForm()

    return render(request, 'patient_book.html', {
        'form': form,
        'doctor': doctor
    })


@login_required
def patient_appointments(request):
    if not is_patient(request.user):
        return redirect('dashboard')

    appointments = Appointment.objects.filter(patient=request.user)
    return render(request, 'patient_appointments.html', {
        'appointments': appointments
    })


@login_required
def cancel_appointment(request, appt_id):
    appt = get_object_or_404(Appointment, id=appt_id, patient=request.user)
    appt.status = 'cancelled'
    appt.save()
    return redirect('patient_appointments')



@login_required
def doctor_appointments(request):
    if not is_doctor(request.user):
        return redirect('dashboard')

    appointments = Appointment.objects.filter(doctor=request.user)
    return render(request, 'doctor_appointments.html', {
        'appointments': appointments
    })


@login_required
def appointment_action(request, appt_id, action):
    if not is_doctor(request.user):
        return redirect('dashboard')

    appt = get_object_or_404(Appointment, id=appt_id, doctor=request.user)

    if action == 'approve':
        appt.status = 'approved'
    elif action == 'reject':
        appt.status = 'rejected'

    appt.save()
    return redirect('doctor_appointments')
