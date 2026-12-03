# Jasmine Manocha — Django Portfolio

Django · Python · HTML/CSS · Vanilla JS · SQLite. Contact form saves to the database and is readable in Django Admin.

## 1. Install
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
## 2. Migrate, create admin, run
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Site: http://127.0.0.1:8000/ · Admin: http://127.0.0.1:8000/admin/ → **Contact messages**.

## 3. Run tests
```bash
python manage.py test
```
## Customise
- **Photo:** replace `main/static/main/images/profile-placeholder.svg` (or add `profile.jpg` and change the `<img src>` in `main/templates/main/index.html`).
- **Resume:** save your PDF as `main/static/main/files/resume.pdf` (no fake resume is shipped; until then the button returns a 404 notice).
- **Projects / info / skills / education:** edit `main/data.py`. Add a project by appending a dict to `PROJECTS`; optional keys `github`, `tech` (list), `image` (e.g. `"main/images/nova.jpg"`, put the file in `main/static/main/images/`). Only add `github`/`tech` once confirmed.
- **Loader:** markup in `templates/main/_loader.html`, styles under `/* LOADER */` in `style.css`, logic at the top of `script.js` (`MIN_MS`, `MAX_MS`).
- **Email notifications (optional):** set `CONTACT_NOTIFY_EMAIL`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` environment variables. Saving to the DB never depends on email.
- **Production:** set `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, then `python manage.py collectstatic`.

## Loader behaviour
Plays once per browser tab session, tracks real readiness (images, fonts, window load), has a 6.5 s fallback, a Skip button (or Esc), is disabled for `prefers-reduced-motion`, and is hidden entirely if JavaScript is off.
