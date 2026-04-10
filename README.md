# JobPortal - Django Job Portal Application

A full-featured job portal built with Django and MySQL (Workbench).

## Features
- Three user roles: Admin, Company/Recruiter, Job Seeker
- Job listings with search & filters
- Application tracking with status updates
- Dashboards for all roles
- Resume uploads, company logos
- Responsive purple/white UI

## Quick Start

### 1. MySQL Setup (Workbench)
Open MySQL Workbench and run `jobportal_schema.sql`, OR just let Django create the tables:
```sql
CREATE DATABASE jobportal_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure settings.py
Edit `jobportal/settings.py` and update the DATABASES section:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'jobportal_db',
        'USER': 'root',          # your MySQL username
        'PASSWORD': 'your_password',  # your MySQL password
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
```bash
python manage.py createsuperuser
```
Then go to `/admin/` and set the user's role to `admin`.

### 6. Run the Server
```bash
python manage.py runserver
```
Visit: http://127.0.0.1:8000

## URL Structure
| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/accounts/login/` | Login |
| `/accounts/register/candidate/` | Candidate registration |
| `/accounts/register/company/` | Company registration |
| `/jobs/` | Job listing with search |
| `/jobs/<id>/` | Job detail |
| `/jobs/create/` | Post a job (company) |
| `/applications/apply/<job_id>/` | Apply for a job |
| `/dashboard/` | Role-based dashboard redirect |
| `/dashboard/candidate/` | Candidate dashboard |
| `/dashboard/company/` | Company dashboard |
| `/dashboard/admin/` | Admin dashboard |
| `/admin/` | Django admin |

## User Roles
- **Admin**: Full access via `/dashboard/admin/` and `/admin/`
- **Company**: Post jobs, view applicants, update application status
- **Candidate**: Browse jobs, apply, track applications

## Project Structure
```
jobportal/
├── accounts/         # User auth, profiles
├── jobs/             # Job listings
├── applications/     # Job applications
├── templates/        # HTML templates
├── static/css/       # Stylesheet
├── media/            # Uploaded files
├── jobportal_schema.sql  # MySQL schema
└── requirements.txt
```
