# Employee Management System

A simple fresher-level Django project with employee CRUD, search, Bootstrap UI and Django admin.

## Requirements
- Python 3.10+
- pip

## Setup (Windows)
```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Setup (macOS/Linux)
```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.
Admin panel: http://127.0.0.1:8000/admin/

## Features
- Add employee
- View employee list
- Edit employee
- Delete employee (with confirmation)
- Search by name, email or department
- Django admin management

## Learning concepts
Django project/app structure, models, migrations, ModelForms, views, URL routing, templates, ORM, CRUD, search and admin.

This is a learning project. Before deploying publicly, configure production settings, environment variables, HTTPS and a production database.
