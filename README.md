# SkillBridge
Local MVP job portal. Python 3.10+ recommended.

## Windows PowerShell setup
```
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations portal
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/. Register a recruiter, post a job, log out, register a candidate, apply, then log in as recruiter and shortlist. Admin: /admin/.

## MySQL option
Create a database `skillbridge` in MySQL. Install `pip install -r requirements-mysql.txt` (native build dependencies may be required). In PowerShell set `$env:MYSQL_DATABASE='skillbridge'`, `$env:MYSQL_USER='root'`, `$env:MYSQL_PASSWORD='your-password'`, then run migrations again. Use a dedicated database account for deployment. SQLite is the default for easy local setup.

## Scope
Role-based registration, login/logout, job posting/editing/closing, search by title/company and location, applications with duplicate protection, recruiter status updates and Django admin. Bootstrap uses a CDN. No resume uploads, email, password reset or deployment configuration yet. Recruiter registration is open for demo purposes. Do not deploy with development settings. Add automated tests, verified recruiter onboarding and production security before public launch.

## Pastel themes
Use the navigation theme button on any portal page. The initial theme follows your device preference; manual choices are saved in browser localStorage. The Django admin retains its own theme controls. Bootstrap is loaded via CDN.
