from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Job, SavedJob
from .forms import JobForm, JobSearchForm
from applications.models import Application


def home(request):
    featured_jobs = Job.objects.filter(is_active=True).select_related('company', 'company__company_profile')[:6]
    total_jobs = Job.objects.filter(is_active=True).count()
    steps = ['Create your account', 'Build your profile', 'Apply for jobs', 'Get hired']
    return render(request, 'home.html', {'featured_jobs': featured_jobs, 'total_jobs': total_jobs, 'steps': steps})

def job_list(request):
    form = JobSearchForm(request.GET or None)
    jobs = Job.objects.filter(is_active=True).select_related('company', 'company__company_profile')

    if form.is_valid():
        keyword = form.cleaned_data.get('keyword')
        location = form.cleaned_data.get('location')
        job_type = form.cleaned_data.get('job_type')
        experience = form.cleaned_data.get('experience')
        if keyword:
            jobs = jobs.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword) | Q(skills_required__icontains=keyword))
        if location:
            jobs = jobs.filter(location__icontains=location)
        if job_type:
            jobs = jobs.filter(job_type=job_type)
        if experience:
            jobs = jobs.filter(experience_level=experience)

    paginator = Paginator(jobs, 10)
    page = request.GET.get('page', 1)
    jobs_page = paginator.get_page(page)

    applied_job_ids = []
    saved_job_ids = []
    if request.user.is_authenticated and request.user.is_candidate():
        applied_job_ids = list(Application.objects.filter(candidate=request.user).values_list('job_id', flat=True))
        saved_job_ids = list(SavedJob.objects.filter(user=request.user).values_list('job_id', flat=True))

    return render(request, 'jobs/job_list.html', {
        'jobs': jobs_page,
        'form': form,
        'applied_job_ids': applied_job_ids,
        'saved_job_ids': saved_job_ids,
        'total_count': jobs.count(),
    })


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    job.views_count += 1
    job.save(update_fields=['views_count'])
    
    has_applied = False
    is_saved = False
    if request.user.is_authenticated and request.user.is_candidate():
        has_applied = Application.objects.filter(candidate=request.user, job=job).exists()
        is_saved = SavedJob.objects.filter(user=request.user, job=job).exists()

    related_jobs = Job.objects.filter(is_active=True, company=job.company).exclude(pk=job.pk)[:3]
    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'has_applied': has_applied,
        'is_saved': is_saved,
        'related_jobs': related_jobs,
    })


@login_required
def job_create(request):
    if not request.user.is_company():
        messages.error(request, 'Only companies can post jobs.')
        return redirect('job_list')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = request.user
            job.save()
            messages.success(request, 'Job posted successfully.')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm()
    return render(request, 'jobs/job_form.html', {'form': form, 'title': 'Post New Job'})


@login_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.company != request.user and not request.user.is_admin():
        messages.error(request, 'Permission denied.')
        return redirect('job_list')
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully.')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm(instance=job)
    return render(request, 'jobs/job_form.html', {'form': form, 'title': 'Edit Job', 'job': job})


@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if job.company != request.user and not request.user.is_admin():
        messages.error(request, 'Permission denied.')
        return redirect('job_list')
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted.')
        return redirect('company_dashboard')
    return render(request, 'jobs/job_confirm_delete.html', {'job': job})


@login_required
def toggle_save_job(request, pk):
    if not request.user.is_candidate():
        return redirect('job_detail', pk=pk)
    job = get_object_or_404(Job, pk=pk)
    saved, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        saved.delete()
        messages.info(request, 'Job removed from saved list.')
    else:
        messages.success(request, 'Job saved successfully.')
    return redirect('job_detail', pk=pk)
