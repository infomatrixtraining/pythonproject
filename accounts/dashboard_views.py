from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from .models import User, CandidateProfile, CompanyProfile
from jobs.models import Job
from applications.models import Application


def dashboard_redirect(request):
    if not request.user.is_authenticated:
        return redirect('login')
    user = request.user
    if user.is_admin() or user.is_superuser:
        return redirect('admin_dashboard')
    elif user.is_company():
        return redirect('company_dashboard')
    else:
        return redirect('candidate_dashboard')


@login_required
def candidate_dashboard(request):
    if not request.user.is_candidate():
        return redirect('dashboard')
    user = request.user
    applications = Application.objects.filter(candidate=user).select_related('job', 'job__company', 'job__company__company_profile').order_by('-applied_at')
    saved_jobs = user.saved_jobs.all().select_related('company', 'company__company_profile') if hasattr(user, 'saved_jobs') else []
    
    stats = {
        'total_applications': applications.count(),
        'shortlisted': applications.filter(status='shortlisted').count(),
        'rejected': applications.filter(status='rejected').count(),
        'pending': applications.filter(status='applied').count(),
    }
    return render(request, 'dashboard/candidate.html', {
        'applications': applications[:10],
        'stats': stats,
    })


@login_required
def company_dashboard(request):
    if not request.user.is_company():
        return redirect('dashboard')
    user = request.user
    jobs = Job.objects.filter(company=user).annotate(app_count=Count('applications')).order_by('-created_at')
    recent_applications = Application.objects.filter(job__company=user).select_related('candidate', 'job').order_by('-applied_at')[:10]
    
    stats = {
        'total_jobs': jobs.count(),
        'active_jobs': jobs.filter(is_active=True).count(),
        'total_applications': Application.objects.filter(job__company=user).count(),
        'shortlisted': Application.objects.filter(job__company=user, status='shortlisted').count(),
    }
    return render(request, 'dashboard/company.html', {
        'jobs': jobs[:10],
        'recent_applications': recent_applications,
        'stats': stats,
    })


@login_required
def admin_dashboard(request):
    if not (request.user.is_admin() or request.user.is_superuser):
        return redirect('dashboard')
    stats = {
        'total_users': User.objects.count(),
        'candidates': User.objects.filter(role='candidate').count(),
        'companies': User.objects.filter(role='company').count(),
        'total_jobs': Job.objects.count(),
        'active_jobs': Job.objects.filter(is_active=True).count(),
        'total_applications': Application.objects.count(),
    }
    recent_jobs = Job.objects.select_related('company', 'company__company_profile').order_by('-created_at')[:8]
    recent_users = User.objects.order_by('-date_joined')[:8]
    return render(request, 'dashboard/admin.html', {'stats': stats, 'recent_jobs': recent_jobs, 'recent_users': recent_users})


@login_required
def admin_users(request):
    if not (request.user.is_admin() or request.user.is_superuser):
        return redirect('dashboard')
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'dashboard/admin_users.html', {'users': users})


@login_required
def toggle_user(request, user_id):
    if not (request.user.is_admin() or request.user.is_superuser):
        return redirect('dashboard')
    user = get_object_or_404(User, id=user_id)
    user.is_active = not user.is_active
    user.save()
    status = 'activated' if user.is_active else 'deactivated'
    messages.success(request, f'User {user.username} has been {status}.')
    return redirect('admin_users')


@login_required
def delete_user(request, user_id):
    if not (request.user.is_admin() or request.user.is_superuser):
        return redirect('dashboard')
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f'User {username} deleted.')
    return redirect('admin_users')
