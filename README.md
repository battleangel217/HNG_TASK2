# HNG_TASK2

Small Django REST API for storing and querying strings and their computed properties (length, palindrome status, character frequency, SHA256 hash, etc.).

## Public demo

The project is deployed at: https://hngtask2-production-9bf5.up.railway.app/

## Quick local setup

Prerequisites
- Python 3.12 (recommended) or a compatible 3.x version
- git

1. Clone the repository and change into the project folder

```bash
git clone <repo-url>  # or use your existing local copy
cd HNG_TASK2
```

2. Create and activate a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Environment variables

This project reads a `.env` file for the Django `SECRET_KEY` (and other env vars if added). Create a `.env` file in the project root with at least:

```
SECRET_KEY=your-secret-key-here
```

Note: a `.env` already exists in this repo for local development. Do NOT commit production secrets to version control.

5. Run database migrations

```bash
python manage.py migrate
```

6. (Optional) Create a superuser to access the Django admin

```bash
python manage.py createsuperuser
```

7. Run the development server

```bash
python manage.py runserver
```

The API will be available at http://127.0.0.1:8000/ (endpoints are documented in `API_DOCS.md`).

## Running in production (example)

You can run with Gunicorn (already in `requirements.txt`):

```bash
gunicorn HNG2.wsgi:application
```

## Tests

Run Django tests (if any):

```bash
python manage.py test
```

## Dependencies

All Python dependencies are pinned in `requirements.txt`. Install them with:

```bash
pip install -r requirements.txt
```

Key packages used
- Django
- Django REST Framework
- python-dotenv

## Notes for contributors

- The API URL base for this project is mounted under `/strings` (see `HNG2/urls.py` and `app1/urls.py`).
- The `app1/urls.py` file contains path patterns that include leading slashes/brace syntax; these should be converted to Django-style path patterns (see `API_DOCS.md` developer notes).

If you add or change endpoints, please update `API_DOCS.md`.
