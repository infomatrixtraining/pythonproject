-- ============================================================
-- JobPortal Database Schema
-- MySQL Workbench Compatible
-- ============================================================

CREATE DATABASE IF NOT EXISTS jobportal_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE jobportal_db;

-- ============================================================
-- 1. Users Table (Custom Django AbstractUser)
-- ============================================================
CREATE TABLE IF NOT EXISTS accounts_user (
    id            BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    password      VARCHAR(128) NOT NULL,
    last_login    DATETIME(6) NULL,
    is_superuser  TINYINT(1) NOT NULL DEFAULT 0,
    username      VARCHAR(150) NOT NULL UNIQUE,
    first_name    VARCHAR(150) NOT NULL DEFAULT '',
    last_name     VARCHAR(150) NOT NULL DEFAULT '',
    email         VARCHAR(254) NOT NULL DEFAULT '',
    is_staff      TINYINT(1) NOT NULL DEFAULT 0,
    is_active     TINYINT(1) NOT NULL DEFAULT 1,
    date_joined   DATETIME(6) NOT NULL,
    role          VARCHAR(20) NOT NULL DEFAULT 'candidate',
    phone         VARCHAR(20) NOT NULL DEFAULT '',
    profile_picture VARCHAR(100) NULL,
    created_at    DATETIME(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 2. Candidate Profile
-- ============================================================
CREATE TABLE IF NOT EXISTS accounts_candidateprofile (
    id               BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    user_id          BIGINT UNSIGNED NOT NULL UNIQUE,
    headline         VARCHAR(200) NOT NULL DEFAULT '',
    bio              LONGTEXT NOT NULL DEFAULT '',
    skills           LONGTEXT NOT NULL DEFAULT '',
    experience_years INT UNSIGNED NOT NULL DEFAULT 0,
    education        VARCHAR(200) NOT NULL DEFAULT '',
    resume           VARCHAR(100) NULL,
    linkedin_url     VARCHAR(200) NOT NULL DEFAULT '',
    github_url       VARCHAR(200) NOT NULL DEFAULT '',
    portfolio_url    VARCHAR(200) NOT NULL DEFAULT '',
    location         VARCHAR(100) NOT NULL DEFAULT '',
    updated_at       DATETIME(6) NOT NULL,
    CONSTRAINT fk_candidateprofile_user FOREIGN KEY (user_id) REFERENCES accounts_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 3. Company Profile
-- ============================================================
CREATE TABLE IF NOT EXISTS accounts_companyprofile (
    id             BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    user_id        BIGINT UNSIGNED NOT NULL UNIQUE,
    company_name   VARCHAR(200) NOT NULL,
    logo           VARCHAR(100) NULL,
    description    LONGTEXT NOT NULL DEFAULT '',
    website        VARCHAR(200) NOT NULL DEFAULT '',
    industry       VARCHAR(100) NOT NULL DEFAULT '',
    company_size   VARCHAR(50) NOT NULL DEFAULT '',
    location       VARCHAR(100) NOT NULL DEFAULT '',
    founded_year   INT UNSIGNED NULL,
    is_verified    TINYINT(1) NOT NULL DEFAULT 0,
    updated_at     DATETIME(6) NOT NULL,
    CONSTRAINT fk_companyprofile_user FOREIGN KEY (user_id) REFERENCES accounts_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 4. Jobs
-- ============================================================
CREATE TABLE IF NOT EXISTS jobs_job (
    id               BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    company_id       BIGINT UNSIGNED NOT NULL,
    title            VARCHAR(200) NOT NULL,
    description      LONGTEXT NOT NULL,
    requirements     LONGTEXT NOT NULL DEFAULT '',
    responsibilities LONGTEXT NOT NULL DEFAULT '',
    skills_required  VARCHAR(500) NOT NULL DEFAULT '',
    location         VARCHAR(100) NOT NULL,
    job_type         VARCHAR(20) NOT NULL DEFAULT 'full-time',
    experience_level VARCHAR(20) NOT NULL DEFAULT 'junior',
    salary_min       INT UNSIGNED NULL,
    salary_max       INT UNSIGNED NULL,
    salary_currency  VARCHAR(10) NOT NULL DEFAULT 'INR',
    deadline         DATE NULL,
    is_active        TINYINT(1) NOT NULL DEFAULT 1,
    views_count      INT UNSIGNED NOT NULL DEFAULT 0,
    created_at       DATETIME(6) NOT NULL,
    updated_at       DATETIME(6) NOT NULL,
    CONSTRAINT fk_job_company FOREIGN KEY (company_id) REFERENCES accounts_user(id) ON DELETE CASCADE,
    INDEX idx_job_company (company_id),
    INDEX idx_job_type (job_type),
    INDEX idx_job_active (is_active),
    INDEX idx_job_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 5. Saved Jobs
-- ============================================================
CREATE TABLE IF NOT EXISTS jobs_savedjob (
    id       BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    user_id  BIGINT UNSIGNED NOT NULL,
    job_id   BIGINT UNSIGNED NOT NULL,
    saved_at DATETIME(6) NOT NULL,
    UNIQUE KEY uq_savedjob (user_id, job_id),
    CONSTRAINT fk_savedjob_user FOREIGN KEY (user_id) REFERENCES accounts_user(id) ON DELETE CASCADE,
    CONSTRAINT fk_savedjob_job  FOREIGN KEY (job_id)  REFERENCES jobs_job(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 6. Applications
-- ============================================================
CREATE TABLE IF NOT EXISTS applications_application (
    id           BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    candidate_id BIGINT UNSIGNED NOT NULL,
    job_id       BIGINT UNSIGNED NOT NULL,
    resume       VARCHAR(100) NULL,
    cover_letter LONGTEXT NOT NULL DEFAULT '',
    status       VARCHAR(20) NOT NULL DEFAULT 'applied',
    notes        LONGTEXT NOT NULL DEFAULT '',
    applied_at   DATETIME(6) NOT NULL,
    updated_at   DATETIME(6) NOT NULL,
    UNIQUE KEY uq_application (candidate_id, job_id),
    CONSTRAINT fk_application_candidate FOREIGN KEY (candidate_id) REFERENCES accounts_user(id) ON DELETE CASCADE,
    CONSTRAINT fk_application_job       FOREIGN KEY (job_id)       REFERENCES jobs_job(id) ON DELETE CASCADE,
    INDEX idx_application_status (status),
    INDEX idx_application_job (job_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- Django Required Tables (run python manage.py migrate for these)
-- These are shown here for reference only
-- ============================================================
-- django_content_type, auth_permission, django_admin_log,
-- django_session, django_migrations are created by Django migrations

SELECT 'JobPortal schema created successfully.' AS status;
