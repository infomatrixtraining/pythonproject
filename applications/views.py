from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Application
from .forms import ApplicationForm, ApplicationStatusForm
from jobs.models import Job


@login_required
def apply_job(request, job_pk):
    if not request.user.is_candidate():
        messages.error(request, 'Only candidates can apply for jobs.')
        return redirect('job_detail', pk=job_pk)
    job = get_object_or_404(Job, pk=job_pk, is_active=True)
    if Application.objects.filter(candidate=request.user, job=job).exists():
        messages.info(request, 'You have already applied for this job.')
        return redirect('job_detail', pk=job_pk)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.candidate = request.user
            app.job = job
            if not app.resume and hasattr(request.user, 'candidate_profile') and request.user.candidate_profile.resume:
                app.resume = request.user.candidate_profile.resume
            app.save()
            messages.success(request, f'Application submitted for {job.title}!')
            return redirect('candidate_dashboard')
    else:
        form = ApplicationForm()
    return render(request, 'applications/apply.html', {'form': form, 'job': job})


@login_required
def application_list(request):
    if request.user.is_candidate():
        applications = Application.objects.filter(candidate=request.user).select_related('job', 'job__company', 'job__company__company_profile')
        return render(request, 'applications/candidate_applications.html', {'applications': applications})
    elif request.user.is_company():
        job_pk = request.GET.get('job')
        applications = Application.objects.filter(job__company=request.user).select_related('candidate', 'candidate__candidate_profile', 'job')
        if job_pk:
            applications = applications.filter(job_id=job_pk)
        paginator = Paginator(applications, 15)
        page_obj = paginator.get_page(request.GET.get('page', 1))
        jobs = Job.objects.filter(company=request.user)
        return render(request, 'applications/company_applications.html', {
            'applications': page_obj, 'jobs': jobs, 'selected_job': job_pk
        })
    return redirect('dashboard')


@login_required
def application_detail(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if application.candidate != request.user and application.job.company != request.user and not request.user.is_admin():
        messages.error(request, 'Permission denied.')
        return redirect('dashboard')
    return render(request, 'applications/application_detail.html', {'application': application})


@login_required
def update_status(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if application.job.company != request.user and not request.user.is_admin():
        messages.error(request, 'Permission denied.')
        return redirect('dashboard')
    if request.method == 'POST':
        form = ApplicationStatusForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, f'Application status updated to {application.get_status_display()}.')
            return redirect('application_list')
    else:
        form = ApplicationStatusForm(instance=application)
    return render(request, 'applications/update_status.html', {'form': form, 'application': application})


@login_required
def withdraw_application(request, pk):
    application = get_object_or_404(Application, pk=pk, candidate=request.user)
    if request.method == 'POST':
        application.status = 'withdrawn'
        application.save()
        messages.info(request, 'Application withdrawn.')
    return redirect('candidate_dashboard')
