# Job Scheduler System

## Overview

The Job Scheduler System is a backend application developed using FastAPI, PostgreSQL, SQLAlchemy, and APScheduler. It allows users to create jobs, schedule them for future execution, automatically process them at the specified time, generate CSV reports, and download the generated reports.

This project was built to understand how real-world organizations automate time-based operations such as onboarding activities, interview notifications, report generation, and other scheduled tasks.

---

## Problem Statement

Many organizations need to perform tasks at specific times. Examples include sending interview invitations, onboarding notifications, generating reports, and processing scheduled operations.

Performing these activities manually can lead to delays, repetitive effort, and human errors. A Job Scheduling System automates these tasks by executing them automatically at the scheduled time.

---

## Features

* Create jobs using REST APIs
* Store job information in PostgreSQL
* Schedule jobs for future execution
* Automatic job execution using APScheduler
* CSV report generation
* Download generated reports
* Job status tracking (PENDING, RUNNING, COMPLETED)
* Application logging
* API documentation using Swagger UI

---

## Technologies Used

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* APScheduler
* Swagger UI

---

## Project Structure

```text
app/
├── routes/
├── services/
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── scheduler.py
├── logger.py
├── main.py

logs/
reports/
```

## Workflow

```text
Create Job
      ↓
Store in PostgreSQL
      ↓
Status = PENDING
      ↓
Wait until scheduled_time
      ↓
APScheduler executes job
      ↓
Generate CSV report
      ↓
Store report path
      ↓
Status = COMPLETED
      ↓
Download report
```

## API Endpoints

### Jobs

* POST /jobs
* GET /jobs
* GET /jobs/{job_id}
* PUT /jobs/{job_id}/status
* DELETE /jobs/{job_id}
* GET /jobs/{job_id}/report

---

## Sample Job Request

```json
{
  "job_name": "Future Test",
  "description": "Testing APScheduler",
  "scheduled_time": "2026-06-14T14:08:00+05:30"
}
```

---

## Future Enhancements

* Email Notification Scheduling
* Retry Failed Jobs
* Authentication & Authorization
* Docker Deployment
* Alembic Database Migrations

---

## Learning Outcomes

Through this project, I gained hands-on experience with:

* REST API Development
* Database Design
* ORM Integration
* Background Job Scheduling
* Logging and Monitoring
* File Generation and Management
* Backend System Architecture

---
