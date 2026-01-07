from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views import View
from django.contrib.auth import logout as auth_lohout

class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        context = {"form": form}
        return render(request, "register.html", context)

    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account Was Created Successfully")
            return redirect('login')
        context = {"form": form}
        return render(request, "register.html", context)

@login_required
def logout(request):
    auth_lohout(request)
    messages.success(request, "You Logout Successfully")
    return redirect('login')

@login_required
def profile_view(request):
    return render(request, 'profile.html')

@login_required
def profile_edit(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=request.user.profile
        )
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    return render(
        request,
        'profile_edit.html',
        {
            'u_form': u_form,
            'p_form': p_form,
        },
    )


@login_required
def dashboard(request):
    return render(request, "dashboard.html")