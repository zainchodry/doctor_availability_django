from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Availability
from .forms import AvailabilityForm

def is_doctor(user):
    return user.profile.role == "doctor"

@login_required
def doctor_dashboard(request):
    if not is_doctor(request.user):
        return redirect('profile')

    return render(request, 'dashboard.html')

@login_required
def availability_list(request):
    if not is_doctor(request.user):
        return redirect('profile')

    availabilities = Availability.objects.filter(doctor=request.user)
    return render(request, 'availability_list.html', {
        'availabilities': availabilities
    })

@login_required
def add_availability(request):
    if not is_doctor(request.user):
        return redirect('profile')

    if request.method == 'POST':
        form = AvailabilityForm(request.POST)
        if form.is_valid():
            av = form.save(commit=False)
            av.doctor = request.user
            av.save()
            return redirect('availability_list')
    else:
        form = AvailabilityForm()

    return render(request, 'availability_form.html', {'form': form})
