# edtech_cms

A Django + Django REST Framework based CMS backend for an EdTech platform.

This project is a content management backend designed for managing website content, courses, careers, media assets, and form submissions through Django Admin, while exposing REST APIs for a frontend application.

The codebase is structured to be suitable both as a technical assessment submission and as a standalone portfolio project.

## Features

- Custom user model for admin users
- Django Admin as the content control panel
- CMS models for pages, courses, careers, media, and submissions
- REST API endpoints for public content delivery
- Search, filtering, and pagination for courses and job positions
- File upload handling for documents and resumes
- PDF validation for uploaded files
- SQLite used for development
- Seed script for generating fully imaginary demo data

## Tech Stack

- Python 3.10+
- Django 4.2+
- Django REST Framework
- SQLite
- Pillow
- python-decouple
- uv

## Project Structure

```text
edtech_cms/
├── manage.py
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── accounts/
│   ├── models.py
│   ├── admin.py
│   └── ...
├── cms/
│   ├── models.py
│   ├── admin.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── seed_imaginary_cms_data.py
│   └── ...
├── media/
├── db.sqlite3
└── .env.example
```

## Main Modules

### Content Management
- SiteMeta
- HomePage
- AboutPage
- ServicesPage
- CareerPage

### Course Management
- Instructor
- Course
- CourseModule
- CourseFAQ

### Career Management
- JobPosition

### Form Submission Management
- ContactSubmission
- DemoRequestSubmission
- AdmissionFormSubmission
- InternshipApplicationSubmission

### Media & Showcase
- GalleryImage
- ProjectCaseStudy
- Partner

## How to Run

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd edtech_cms
```

### 2. Create environment file

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=*
```

### 3. Install dependencies using uv

If using a lockfile setup:

```bash
uv sync
```

Or install the core packages manually:

```bash
uv add django djangorestframework pillow python-decouple
```

### 4. Apply migrations

```bash
uv run python manage.py makemigrations
uv run python manage.py migrate
```

### 5. Create a superuser

```bash
uv run python manage.py createsuperuser
```

### 6. Run the development server

```bash
uv run python manage.py runserver
```

Open:
- Admin panel: `http://127.0.0.1:8000/admin/`
- API base path: `http://127.0.0.1:8000/api/v1/`

## Optional: Seed Imaginary Demo Data

This project includes a script that generates fully fictional demo content, including placeholder images and PDFs, for testing and showcasing the admin/API flow.

Run Django shell:

```bash
uv run python manage.py shell
```

Then run:

```python
from cms.seed_imaginary_cms_data import seed
seed()
```

## API Endpoints

### Content APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/site/meta/` | Get global site configuration |
| GET | `/api/v1/pages/home/` | Get home page content |
| GET | `/api/v1/pages/about/` | Get about page content |
| GET | `/api/v1/pages/services/` | Get services page content |

### Course APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/courses/` | List courses with pagination and filters |
| GET | `/api/v1/courses/<slug>/` | Get course detail with nested modules and FAQs |
| GET | `/api/v1/courses/search/?q=query` | Search courses |

Supported query params for `/api/v1/courses/`:
- `page`
- `limit`
- `category`
- `level`
- `featured`

### Career APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/careers/page/` | Get career page content |
| GET | `/api/v1/careers/positions/` | List job positions with filters |
| GET | `/api/v1/careers/positions/<id>/` | Get job position detail |

Supported query params for `/api/v1/careers/positions/`:
- `page`
- `limit`
- `job_type`
- `department`
- `status`
- `featured`

### Gallery APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/gallery/` | List gallery images |
| GET | `/api/v1/projects/` | List project case studies |
| GET | `/api/v1/partners/` | List partners |

Supported query params for `/api/v1/gallery/`:
- `category`

### Form Submission APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/forms/contact/` | Submit contact form |
| POST | `/api/v1/forms/demo-request/` | Submit demo request |
| POST | `/api/v1/forms/admission/` | Submit admission form with PDF upload |
| POST | `/api/v1/forms/internship-apply/<job_position_id>/` | Submit internship application with PDF resume |

## File Upload Rules

### Admission Form
- Content-Type: `multipart/form-data`
- File field: `documents`
- File must be PDF
- Max size: 5MB

### Internship Application
- Content-Type: `multipart/form-data`
- File field: `resume`
- File must be PDF
- Max size: 5MB

## Admin Features

- List display for major models
- Search and filtering support
- Inline editing for course modules and FAQs
- CSV export actions for submission models
- Mark as read action for contact/demo submissions
- Image preview in admin list/detail pages
- Read-only timestamps and generated fields
- Singleton-style admin flow for site/page configuration models

## Development Database

This project uses **SQLite** as the development database.

Default database file:

```text
db.sqlite3
```

## Known Limitations / Future Improvements

- Stronger validation can be added for phone numbers and JSON payload structure
- Duplicate submission prevention can be improved
- API authentication/permissions can be added for protected endpoints
- Production settings, deployment config, and cloud media storage are not included
- Automated tests can be added for serializers, views, and admin actions

## Useful Commands

```bash
uv run python manage.py makemigrations
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

## Notes

- SQLite is used for local development.
- Django Admin is the primary CMS control panel.
- The project can be adapted to different frontend clients consuming the REST API.

## License

This project is for learning, experimentation, technical evaluation, and portfolio use.
