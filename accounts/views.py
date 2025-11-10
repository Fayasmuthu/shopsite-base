from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm

@login_required
def dashboard(request):
    user = request.user
    if user.is_superuser:
        role = 'Admin'
    else:
        role = user.role.title()
    return render(request, 'accounts/dashboard.html', {'role': role})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created. You can login now.')
            return redirect('accounts:login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})
