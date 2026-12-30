# Smart Emergency Response and Dispatch Platform

A Django application for submitting and tracking emergency reports. Users can register, provide incident details and review the status of reports they have submitted.

## Features

- User registration and login
- Emergency reports for police, fire, ambulance, FRSC and NEMA services
- Severity selection
- State, local government area and street address fields
- Optional GPS coordinates
- Personal report history
- Report tracking by reference number
- Emergency contacts and response guidance pages

## Technology

- Python
- Django
- SQLite for local development
- PostgreSQL support through `DATABASE_URL`
- WhiteNoise for static files
- Gunicorn for deployment

## Local Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On macOS or Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` into your local environment file and set the values before starting the server. Replace the sample secret with a long random value.

```text
DJANGO_SECRET_KEY=replace-with-a-long-random-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

Create and apply database migrations, then create an administrator account:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The application is available at `http://127.0.0.1:8000/`.

## Deployment Configuration

Set `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS` and `DATABASE_URL` in the hosting provider's environment settings. Keep `DJANGO_DEBUG` disabled in production. Do not commit real credentials or production database URLs.

## Project Limitations

This project provides an emergency reporting and tracking workflow. It does not connect directly to emergency service dispatch systems and must not be treated as a replacement for official emergency numbers.

## Repository

[View source code](https://github.com/Tommy278710/smart-emergency-response)
