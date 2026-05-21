# Keithabetse Moleleki — Developer Profile
### Django + XAMPP + VS Code Setup Guide

---

## Prerequisites
- Python 3.10+ installed  →  https://www.python.org/downloads/
- XAMPP installed & running  →  https://www.apachefriends.org/
- VS Code installed  →  https://code.visualstudio.com/

---

## Step 1 — Start XAMPP MySQL
1. Open XAMPP Control Panel
2. Click **Start** next to **MySQL**
3. Open **phpMyAdmin** (http://localhost/phpmyadmin)
4. Create a new database called `keithabetse_profile`

---

## Step 2 — Open Project in VS Code
1. Open VS Code
2. **File → Open Workspace from File…**
3. Select `keithabetse_profile.code-workspace`

---

## Step 3 — Create Virtual Environment
Open the VS Code terminal (`Ctrl + `` ` ``) and run:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

---

## Step 4 — Install Dependencies
```bash
pip install -r requirements.txt
```

> **Note:** `mysqlclient` requires MySQL headers.  
> If installation fails, install via: `pip install PyMySQL` and add to `keithabetse_profile/__init__.py`:
> ```python
> import pymysql
> pymysql.install_as_MySQLdb()
> ```

---

## Step 5 — Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Step 6 — Load Sample Data
```bash
python manage.py loaddata profile_app/fixtures/initial_data.json
```

---

## Step 7 — Create Admin User
```bash
python manage.py createsuperuser
```

---

## Step 8 — Run the Server
```bash
python manage.py runserver
```

Or press **F5** in VS Code to use the debugger.

---

## Access the App
| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Profile website |
| http://127.0.0.1:8000/admin/ | Django admin panel |

---

## Editing Your Profile
1. Go to http://127.0.0.1:8000/admin/
2. Log in with your superuser credentials
3. Click **Profile** → edit your information, add skills, experience, etc.
4. Upload a profile photo under **Profile image**

---

## Project Structure
```
keithabetse_profile/
│
├── keithabetse_profile/        ← Django project config
│   ├── settings.py             ← Database & app settings
│   ├── urls.py                 ← URL routing
│   └── wsgi.py
│
├── profile_app/                ← Main application
│   ├── models.py               ← Database models
│   ├── views.py                ← Page logic
│   ├── forms.py                ← Contact form
│   ├── admin.py                ← Admin panel config
│   ├── urls.py                 ← App URLs
│   ├── fixtures/
│   │   └── initial_data.json   ← Sample data
│   ├── templates/profile_app/
│   │   └── index.html          ← Main HTML template
│   └── static/profile_app/
│       ├── css/style.css       ← Stylesheet
│       └── js/main.js          ← JavaScript
│
├── manage.py
├── requirements.txt
└── keithabetse_profile.code-workspace
```

---

## Switching to SQLite (no XAMPP needed)
Open `keithabetse_profile/settings.py` and set the environment variable:

```bash
set DJANGO_USE_SQLITE=True
```

Or locally add this to your environment before running Django.

---

## Deploying to Render
This project is configured for easy Render deployment.

1. Push your repository to GitHub.
2. Create a new Web Service on Render.
3. Connect the service to your GitHub repo.
4. Use the build command:

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

5. Use the start command:

```bash
gunicorn keithabetse_profile.wsgi --log-file -
```

6. Set these environment variables on Render:

- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS=keithabetse.moleleki.is-a.dev`
- `DJANGO_SECRET_KEY=<your-secret-key>`
- `DJANGO_USE_SQLITE=True`

If you want to use a managed database instead, set `DATABASE_URL` to your database connection string and leave `DJANGO_USE_SQLITE` unset.

---

## Local helper scripts
Use these helper scripts if copy/paste is not working in Git Bash.

- `git-push.sh` — initializes the repo and pushes to GitHub
- `local-start.sh` — installs dependencies and starts Django using SQLite

Before running `git-push.sh`, open it and replace `https://github.com/<your-user>/<your-repo>.git` with your GitHub repository URL.

Run in Git Bash:

```bash
bash git-push.sh
bash local-start.sh
```

---

## Custom domain setup
Once Render finishes deployment:

1. In Render, add `keithabetse.moleleki.is-a.dev` as a custom domain.
2. Copy the DNS target Render gives you.
3. Create a CNAME record with your DNS provider for `keithabetse.moleleki.is-a.dev` pointing to that target.
4. Wait for DNS propagation and verify the site loads.

---

## GitHub Deployment Helper
A helper script is included to initialize git and push your repo to GitHub once Git is installed locally.

Run this from the project root:

```powershell
Set-Location .\keithabetse_profile
.\deploy-to-github.ps1 -RepoUrl https://github.com/<your-user>/<your-repo>.git
```

If Git is not installed, install it first from https://git-scm.com/downloads.
