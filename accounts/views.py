from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LoginView
from .forms import CandidateRegisterForm, CompanyRegisterForm, LoginForm, CandidateProfileForm, CompanyProfileForm, UserUpdateForm
from .models import User, CandidateProfile, CompanyProfile


def register_candidate(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CandidateRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome!')
            return redirect('candidate_dashboard')
    else:
        form = CandidateRegisterForm()
    return render(request, 'accounts/register_candidate.html', {'form': form})


def register_company(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CompanyRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Company account created. Welcome!')
            return redirect('company_dashboard')
    else:
        form = CompanyRegisterForm()
    return render(request, 'accounts/register_company.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


@login_required
def profile_edit(request):
    user = request.user
    user_form = UserUpdateForm(instance=user)
    
    if user.is_candidate():
        profile, _ = CandidateProfile.objects.get_or_create(user=user)
        profile_form = CandidateProfileForm(instance=profile)
        if request.method == 'POST':
            user_form = UserUpdateForm(request.POST, request.FILES, instance=user)
            profile_form = CandidateProfileForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, 'Profile updated successfully.')
                return redirect('profile_edit')
        return render(request, 'accounts/profile_edit.html', {'user_form': user_form, 'profile_form': profile_form})
    
    elif user.is_company():
        profile, _ = CompanyProfile.objects.get_or_create(user=user, defaults={'company_name': user.username})
        profile_form = CompanyProfileForm(instance=profile)
        if request.method == 'POST':
            user_form = UserUpdateForm(request.POST, request.FILES, instance=user)
            profile_form = CompanyProfileForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, 'Company profile updated successfully.')
                return redirect('profile_edit')
        return render(request, 'accounts/profile_edit.html', {'user_form': user_form, 'profile_form': profile_form})
    
    return redirect('dashboard')
