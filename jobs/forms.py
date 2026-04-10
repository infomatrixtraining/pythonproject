from django import forms
from .models import Job

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'requirements', 'responsibilities', 'skills_required',
                  'location', 'job_type', 'experience_level', 'salary_min', 'salary_max',
                  'salary_currency', 'deadline', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
            'responsibilities': forms.Textarea(attrs={'rows': 4}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'skills_required': forms.TextInput(attrs={'placeholder': 'e.g. Python, Django, MySQL, REST API'}),
        }


class JobSearchForm(forms.Form):
    keyword = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Job title, skills, keywords...'}))
    location = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'City or location'}))
    job_type = forms.ChoiceField(required=False, choices=[('', 'All Types')] + Job.JOB_TYPE_CHOICES)
    experience = forms.ChoiceField(required=False, choices=[('', 'All Levels')] + Job.EXPERIENCE_CHOICES)
