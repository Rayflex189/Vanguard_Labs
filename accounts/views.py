from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.views.generic import FormView, UpdateView, TemplateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.http import JsonResponse, HttpResponseRedirect
from django.db.models import Q

from .models import User, LoginHistory

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def user_login_view(request):
    if request.user.is_authenticated:
        if request.user.is_client():
            return redirect('portal:dashboard')
        return redirect('dashboard:index')

    if request.method == 'POST':
        login_input = request.POST.get('login_input', '').strip()
        password = request.POST.get('password', '').strip()
        remember = request.POST.get('remember_me') == 'on'

        # Authenticate by Email or Username
        user_obj = User.objects.filter(Q(email__iexact=login_input) | Q(username__iexact=login_input)).first()
        if user_obj and user_obj.check_password(password):
            if user_obj.is_deactivated:
                messages.error(request, 'Your account is deactivated. Please contact Vanguard Labs support.')
                return render(request, 'accounts/login.html')

            login(request, user_obj)
            if not remember:
                request.session.set_expiry(0)

            # Record login history
            LoginHistory.objects.create(
                user=user_obj,
                ip_address=get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )

            messages.success(request, f'Welcome back, {user_obj.first_name or user_obj.username}!')
            
            if user_obj.is_client():
                return redirect('portal:dashboard')
            return redirect('dashboard:index')
        else:
            messages.error(request, 'Invalid email/username or password credentials.')

    return render(request, 'accounts/login.html')


def user_register_view(request):
    if request.user.is_authenticated:
        return redirect('core:home')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip() or email.split('@')[0]
        password = request.POST.get('password', '').strip()
        full_name = request.POST.get('full_name', '').strip()
        company = request.POST.get('company', '').strip()
        role = request.POST.get('role', 'client')

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'accounts/register.html')

        first_name = full_name.split()[0] if full_name else ''
        last_name = ' '.join(full_name.split()[1:]) if len(full_name.split()) > 1 else ''

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            company=company,
            role=role if role in dict(User.ROLE_CHOICES) else 'client'
        )
        login(request, user)
        messages.success(request, 'Account created successfully!')
        
        if user.is_client():
            return redirect('portal:dashboard')
        return redirect('dashboard:index')

    return render(request, 'accounts/register.html')


@login_required
def user_logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out securely.')
    return redirect('core:home')


@login_required
def profile_view(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.phone = request.POST.get('phone', user.phone)
        user.company = request.POST.get('company', user.company)
        user.bio = request.POST.get('bio', user.bio)
        user.notify_email = request.POST.get('notify_email') == 'on'
        user.notify_in_app = request.POST.get('notify_in_app') == 'on'
        
        if 'avatar' in request.FILES:
            user.avatar = request.FILES['avatar']
            
        user.save()
        messages.success(request, 'Your profile settings have been updated.')
        return redirect('accounts:profile')

    login_history = LoginHistory.objects.filter(user=request.user)[:10]
    return render(request, 'accounts/profile.html', {'login_history': login_history})


@login_required
def deactivate_account_view(request):
    if request.method == 'POST':
        request.user.is_deactivated = True
        request.user.save()
        logout(request)
        messages.warning(request, 'Your account has been deactivated.')
        return redirect('core:home')
    return redirect('accounts:profile')
