# Gym Membership Management System

A Django-based gym membership management application for creating, viewing, updating, and deleting gym members. The project includes a server-rendered Bootstrap interface and a Django REST Framework API.

## Features

- Add, view, edit, and delete gym members
- Store member name, age, city, and membership type
- Choose from:
  - Personal Trainer
  - Without Trainer
  - Cardio
- REST API for list, create, retrieve, update, and delete operations
- Django admin integration
- Form validation, including a minimum age of one
- Bootstrap-based responsive interface
- API tests using Django REST Framework's `APITestCase`

## Technology Stack

- Python
- Django 5.2
- Django REST Framework
- MySQL
- mysqlclient
- HTML, CSS, and Bootstrap 5

## Project Structure

```text
gym_membershippro/
|-- manage.py
|-- README.md
|-- gym_management/
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   `-- wsgi.py
`-- members/
    |-- admin.py
    |-- api_urls.py
    |-- api_views.py
    |-- forms.py
    |-- models.py
    |-- serializers.py
    |-- tests.py
    |-- urls.py
    |-- views.py
    |-- migrations/
    `-- templates/
        `-- members/
```

## Member Model

Each member has the following fields:

| Field | Type | Description |
|---|---|---|
| `id` | Integer | Automatically generated primary key |
| `name` | String | Member name, maximum 100 characters |
| `age` | Positive integer | Must be at least 1 |
| `city` | String | Member city, maximum 100 characters |
| `membership_type` | Choice | Personal Trainer, Without Trainer, or Cardio |

## Prerequisites

Before running the project, install:

- Python 3.10 or newer
- MySQL Server
- pip
- A virtual environment tool such as `venv`

## Installation

### 1. Navigate to the project directory

```powershell
cd "D:\Python Training\gym_membershippro"
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, activate it for the current PowerShell session with:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Install required packages

Install the packages used by this project:

```powershell
python -m pip install django djangorestframework mysqlclient
```

### 4. Create the MySQL database

Open MySQL and run:

```sql
CREATE DATABASE gym_membership CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

The database configuration is in `gym_management/settings.py`. Update the database name, username, password, host, and port to match your local MySQL installation.

For a local development setup, the default configuration uses:

```text
Database: gym_membership
User: root
Password: configured in settings.py
Host: localhost
Port: 3306
```

Important: Do not commit real database passwords or secret keys. Before production use, move sensitive values to environment variables and set `DEBUG = False`.

### 5. Apply database migrations

```powershell
python manage.py migrate
```

### 6. Create an administrator account

```powershell
python manage.py createsuperuser
```

Follow the prompts to enter a username, email address, and password.

### 7. Start the development server

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Application URLs

| Page | URL |
|---|---|
| Member list | `http://127.0.0.1:8000/` |
| Add member | `http://127.0.0.1:8000/add/` |
| Edit member | `http://127.0.0.1:8000/edit/<id>/` |
| Delete member | `http://127.0.0.1:8000/delete/<id>/` |
| Django admin | `http://127.0.0.1:8000/admin/` |

## REST API

The API base URL is:

```text
http://127.0.0.1:8000/api/members/
```

### Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/members/` | List all members |
| `POST` | `/api/members/` | Create a member |
| `GET` | `/api/members/<id>/` | Retrieve one member |
| `PUT` | `/api/members/<id>/` | Replace member details |
| `PATCH` | `/api/members/<id>/` | Update selected member fields |
| `DELETE` | `/api/members/<id>/` | Delete a member |

### Example create request

```json
{
  "name": "Sumit",
  "age": 23,
  "city": "Navi Mumbai",
  "membership_type": "Personal Trainer"
}
```

PowerShell example:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/members/" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"name":"Sumit","age":23,"city":"Navi Mumbai","membership_type":"Personal Trainer"}'
```

`PUT` requests must provide all writable fields. `PATCH` requests may provide only the fields that need updating.

Valid membership types:

- `Personal Trainer`
- `Without Trainer`
- `Cardio`

## Django Admin

Members can also be managed through Django's admin interface at `/admin/`.

The admin member view supports:

- Listing member ID, name, age, city, and membership type
- Filtering by membership type
- Searching by name or city
- Creating, editing, and deleting members

## Running Tests

Run all project tests:

```powershell
python manage.py test
```

Run only the `members` app tests:

```powershell
python manage.py test members
```

The current API tests cover:

- Listing members
- Creating a member
- Updating a member
- Deleting a member

## Development Commands

Check for project configuration issues:

```powershell
python manage.py check
```

Create migration files after changing models:

```powershell
python manage.py makemigrations
```

Apply migrations:

```powershell
python manage.py migrate
```

Open the Django shell:

```powershell
python manage.py shell
```

## Troubleshooting

### Cannot connect to MySQL

- Confirm that MySQL is running.
- Verify the database name and credentials in `gym_management/settings.py`.
- Confirm that MySQL is listening on the configured host and port.
- Ensure the MySQL database `gym_membership` already exists.

### mysqlclient installation fails

Install and build dependencies for Python and MySQL, then retry:

```powershell
python -m pip install --upgrade pip
python -m pip install mysqlclient
```

### Migration or table errors

Ensure the database is accessible, then run:

```powershell
python manage.py migrate
```

### Missing virtual environment packages

Activate the virtual environment and reinstall the dependencies:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install django djangorestframework mysqlclient
```
