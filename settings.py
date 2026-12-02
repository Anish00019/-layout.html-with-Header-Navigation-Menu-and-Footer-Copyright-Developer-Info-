SECRET_KEY = "django-insecure-lab-key"
DEBUG = True
ALLOWED_HOSTS = ["*"]
ROOT_URLCONF = "layout_app.urls"
INSTALLED_APPS = ["layout_app"]
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    },
]
