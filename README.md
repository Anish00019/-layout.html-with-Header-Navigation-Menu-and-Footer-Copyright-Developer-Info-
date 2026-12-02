# Program 14: layout.html with Header, Navigation Menu and Footer

Django lab program with a base `layout.html` that has a header with a navigation menu and a footer with copyright and developer information. The Home, About Us, and Contact Us pages extend this layout using template inheritance.

## Run

```bash
python -m pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000/

| Page       | URL          |
|------------|--------------|
| Home       | `/`          |
| About Us   | `/about/`    |
| Contact Us | `/contact/`  |

## Files

- `layout_app/templates/layout.html` — base layout (header, nav menu, footer).
- `layout_app/templates/home.html`, `about.html`, `contact.html` — child pages using `{% extends "layout.html" %}`.
- `layout_app/views.py` — views for the three pages.
- `layout_app/urls.py` — app URL routes.
- `config/` — minimal Django settings and project URLs.
- `manage.py` — command-line entry point required to run Django.
- `requirements.txt` — Django dependency.
