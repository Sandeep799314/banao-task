from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

def dashboard(request):
    user = request.user
    if user.user_type == 'patient':
        return render(request, 'registration/patient_dashboard.html', {'user': user})
    elif user.user_type == 'doctor':
        return render(request, 'registration/doctor_dashboard.html', {'user': user})
