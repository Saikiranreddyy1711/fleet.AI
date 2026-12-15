from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import FleetUserCreationForm, FleetAuthenticationForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard_router')
        
    if request.method == 'POST':
        form = FleetAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('core:dashboard_router')
        else:
            messages.error(request, 'Invalid email or password.')
    else:
        form = FleetAuthenticationForm()
        
    return render(request, 'accounts/login.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard_router')
        
    if request.method == 'POST':
        form = FleetUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to Fleet AI.')
            return redirect('core:dashboard_router')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = FleetUserCreationForm()
        
    return render(request, 'accounts/register.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out safely.')
    return redirect('home')

def forgot_password_view(request):
    return render(request, 'accounts/forgot_password.html')

def admin_login_view(request):
    if request.user.is_authenticated:
        from .models import User
        if request.user.role in [User.Role.ADMINISTRATOR, User.Role.SUPER_ADMIN]:
            return redirect('admin_portal:dashboard')
        else:
            logout(request)
            messages.error(request, 'You do not have administrative privileges.')
            
    if request.method == 'POST':
        form = FleetAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            from .models import User
            if user.role in [User.Role.ADMINISTRATOR, User.Role.SUPER_ADMIN]:
                login(request, user)
                messages.success(request, f'Welcome back, Admin {user.first_name}!')
                return redirect('admin_portal:dashboard')
            else:
                messages.error(request, 'This portal is restricted to administrators.')
        else:
            messages.error(request, 'Invalid email or password.')
    else:
        form = FleetAuthenticationForm()
        
    return render(request, 'accounts/admin_login.html', {'form': form})
