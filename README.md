# SkillSync Backend

## Overview

SkillSync is a career intelligence platform that analyzes a user's resume, identifies skill gaps, recommends suitable career roles, generates personalized learning roadmaps, and suggests projects to improve job readiness.

The backend is built with Django REST Framework and uses a rule-based skill extraction engine to analyze resume content, compare it against predefined role requirements, and generate personalized career insights.

---

## Features

- User Registration & JWT Authentication
- User Profile Management
- PDF Resume Upload & Text Extraction
- Skill Extraction & Normalization
- Skill Gap Analysis
- Career Role Recommendation
- Personalized Learning Roadmap
- Project Recommendations Based on Missing Skills

---

## Tech Stack

**Backend**
- Python
- Django
- Django REST Framework (DRF)

**Authentication**
- Simple JWT

**Database**
- SQLite (Local Development)
- PostgreSQL (Production - Render)

**Deployment**
- Render
- Gunicorn
- WhiteNoise

**Libraries**
- PyPDF
- dj-database-url

---

## Workflow

```text

                      User Registration / Login
                                 │
                                 ▼
                          Complete Profile
                                 │
                                 ▼
                          Upload PDF Resume
                                 │
                                 ▼
                ┌────────────────┴────────────────┐
                │                                 │
                ▼                                 ▼
        Select Target Role              Recommend Career Roles
                │                          (Optional Step)
                │                                 │
                └───────────────┬─────────────────┘
                                ▼
                       Analyze Skill Gaps
                ┌───────────────┴───────────────┐
                ▼                               ▼
         Learning Roadmap            Project Recommendations

```

---

## API Endpoints

| Method    | Endpoint                      | Description            |
| --------- | ----------------------------- | ---------------------- |
| POST      | `/api/users/signup/`          | Register user          |
| POST      | `/api/auth/login/`            | User login             |
| POST      | `/api/auth/refresh/`          | Refresh JWT token      |
| GET / PUT | `/api/users/profile/`         | Manage profile         |
| POST      | `/api/resume/upload/`         | Upload resume          |
| GET       | `/api/resume/status/`         | Check resume status    |
| GET       | `/api/skills/recommend-role/` | Recommend career roles |
| POST      | `/api/skills/analyze/`        | Analyze skill gaps     |

---

## Project Structure

```text
skillsync-backend/
│
├── backend/
│   ├── resume/
│   ├── skills/
│   ├── users/
│   ├── skillsync/
│   ├── manage.py
│   └── requirements.txt
│
├── docs/
├── .gitignore
└── README.md
```

---

## Setup

### Clone Repository

```bash
git clone <repository-url>
cd skillsync-backend
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Navigate to the Backend Directory

```bash
cd backend
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run Server

```bash
python manage.py runserver
```

Server will run at:

```text
http://127.0.0.1:8000/
```

---

## Future Enhancements

- Job Description Matching
- AI Resume Feedback
- Learning Resource Recommendations
- Docker Deployment

---

## Live Demo

- **Frontend:** https://skillsync-frontend-rho.vercel.app
- **Backend API:** https://skillsync-backend-5k38.onrender.com

---

## Author

**Archana Gawari**

Full Stack Developer | Python | Django | React
