import os


SECRET_KEY = os.environ["ERP_SECRET_KEY"]
DEBUG = False
ALLOWED_HOSTS = os.environ.get("ERP_ALLOWED_HOSTS", "localhost,127.0.0.1,testserver").split(",")
ROOT_URLCONF = "erp.urls"
WSGI_APPLICATION = "erp.wsgi.application"
INSTALLED_APPS = ["rest_framework"]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
]
REST_FRAMEWORK = {"UNAUTHENTICATED_USER": None}
USE_TZ = True
TIME_ZONE = "Asia/Kolkata"
LANGUAGE_CODE = "en"
LANGUAGES = [("en", "English"), ("ta", "Tamil")]


def postgres_config(prefix):
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ[f"{prefix}_NAME"],
        "USER": os.environ[f"{prefix}_USER"],
        "PASSWORD": os.environ.get(f"{prefix}_PASSWORD", ""),
        "HOST": os.environ.get(f"{prefix}_HOST", "127.0.0.1"),
        "PORT": os.environ.get(f"{prefix}_PORT", "5432"),
        "OPTIONS": {"connect_timeout": 3},
    }


DATABASES = {
    "default": postgres_config("ERP_SCHOOL_DB"),
    "control": postgres_config("ERP_CONTROL_DB"),
}
