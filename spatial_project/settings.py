# spatial_project/settings.py
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")  # loads .env if present

SECRET_KEY = "django-insecure-replace-this-for-prod"
DEBUG = True
ALLOWED_HOSTS = []

# decide mode BEFORE any GIS imports
USE_SPATIAL = os.getenv("USE_SPATIAL", "true").lower() in ("1", "true", "yes")

# Core apps (do NOT place 'django.contrib.gis' or 'rest_framework_gis' here)
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "rest_framework",     # ok to keep
    "spatial_api",
]

# Add GeoDjango only when explicitly enabled
if USE_SPATIAL:
    INSTALLED_APPS.insert(0, "django.contrib.gis")
    # If you *must* include rest_framework_gis (it is not required in INSTALLED_APPS),
    # include it only when USE_SPATIAL is True:
    INSTALLED_APPS.append("rest_framework_gis")

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "spatial_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "spatial_project.wsgi.application"

# Database backend chosen by USE_SPATIAL
if USE_SPATIAL:
    DATABASES = {
        "default": {
            "ENGINE": "django.contrib.gis.db.backends.spatialite",
            "NAME": str(BASE_DIR / "db.sqlite3"),
        }
    }
    SPATIALITE_LIBRARY_PATH = os.getenv("SPATIALITE_LIBRARY_PATH", "")
    GDAL_LIBRARY_PATH = os.getenv("GDAL_LIBRARY_PATH", "")
else:
    DATABASES = {
        "default": {"ENGINE": "django.db.backends.sqlite3", "NAME": str(BASE_DIR / "db.sqlite3")}
    }
    SPATIALITE_LIBRARY_PATH = ""
    GDAL_LIBRARY_PATH = ""

AUTH_PASSWORD_VALIDATORS = []
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_L10N = True
USE_TZ = True

STATIC_URL = "/static/"

REST_FRAMEWORK = {
    "DEFAULT_RENDERER_CLASSES": ("rest_framework.renderers.JSONRenderer",),
    "DEFAULT_PARSER_CLASSES": ("rest_framework.parsers.JSONParser",),
}
