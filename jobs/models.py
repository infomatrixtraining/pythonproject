from django.db import models
from accounts.models import User


class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ('full-time', 'Full Time'),
        ('part-time', 'Part Time'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
        ('freelance', 'Freelance'),
    ]
    EXPERIENCE_CHOICES = [
        ('fresher', 'Fresher (0-1 yr)'),
        ('junior', 'Junior (1-3 yrs)'),
        ('mid', 'Mid-Level (3-5 yrs)'),
        ('senior', 'Senior (5-8 yrs)'),
        ('lead', 'Lead (8+ yrs)'),
    ]

    company = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jobs', limit_choices_to={'role': 'company'})
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    responsibilities = models.TextField(blank=True)
    skills_required = models.CharField(max_length=500, blank=True, help_text='Comma-separated')
    location = models.CharField(max_length=100)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full-time')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='junior')
    salary_min = models.PositiveIntegerField(null=True, blank=True)
    salary_max = models.PositiveIntegerField(null=True, blank=True)
    salary_currency = models.CharField(max_length=10, default='INR')
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def skills_list(self):
        return [s.strip() for s in self.skills_required.split(',') if s.strip()]

    def salary_display(self):
        if self.salary_min and self.salary_max:
            return f"{self.salary_currency} {self.salary_min:,} - {self.salary_max:,}"
        elif self.salary_min:
            return f"{self.salary_currency} {self.salary_min:,}+"
        return "Not Disclosed"

    def __str__(self): return f"{self.title} at {self.company.company_profile.company_name if hasattr(self.company, 'company_profile') else self.company.username}"

    class Meta:
        ordering = ['-created_at']


class SavedJob(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_jobs')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='saved_by')
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'job')

    def __str__(self): return f"{self.user.username} saved {self.job.title}"
