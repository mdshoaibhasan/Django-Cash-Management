# Django Cash Management

A personal cash and expense tracker built with Django. Each user signs up, records money coming in and going out, and sees their totals on a dashboard.

## Features

- User registration, login and logout (custom user model)
- Profile with name, occupation, address and photo
- Add, edit, list and delete cash income entries (source, amount, description)
- Add, edit and delete expenses
- Dashboard with total income, total expense and savings (income minus expense) for the signed-in user
- Every record belongs to its user, so users only see their own data

## Tech stack

- Python, Django
- SQLite
- Django templates with Bootstrap
- Pillow (profile images), WhiteNoise (static files), Gunicorn

## Getting started

```bash
git clone https://github.com/mdshoaibhasan/Django-Cash-Management.git
cd Django-Cash-Management
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # optional, for /admin/
python manage.py runserver
```

Open http://127.0.0.1:8000/ to register, then log in at /login/ to reach the dashboard.

Set `DJANGO_SECRET_KEY` in your environment before running in production (see `.env.example`). Without it, a development-only key is used. `migrate` creates a fresh `db.sqlite3`, which stays out of git.

## Project structure

```
shoaib_managecash/   Django project settings and URLs
manageCash/          App: models, forms, views, templates
```

## Author

MD Shoaib Hasan ([@mdshoaibhasan](https://github.com/mdshoaibhasan))
