# ec/settings.py

from pathlib import Path
from decouple import config
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick‑start development settings - unsuitable for production
SECRET_KEY = 'django-insecure-fzacx4wa(8sry&8cqv5hq^%^%!nuwbws%2ug930&fc%ma5#^yv'
DEBUG = True
ALLOWED_HOSTS = []


# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ec.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],                      # tambahkan jika punya folder templates di luar app
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'app.context_processors.cart_wishlist_counts',
            ],
        },
    },
]


WSGI_APPLICATION = 'ec.wsgi.application'


# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',   # Path objek, operator "/" valid
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]


# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'     # atau 'Asia/Jakarta' jika ingin pakai zona lokal
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
# folder untuk development
# STATIC_ROOT = BASE_DIR / 'staticfiles'          # uncomment untuk collectstatic produksi

# Media files (upload user)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media' 
LOGIN_REDIRECT_URL = '/profile/'                  # path folder media


# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"                        

# konfigurasi Midtrans
MIDTRANS_SERVER_KEY = config("MIDTRANS_SERVER_KEY")
MIDTRANS_CLIENT_KEY = config("MIDTRANS_CLIENT_KEY")
MIDTRANS_IS_PRODUCTION = config(
    "MIDTRANS_IS_PRODUCTION",
    default=False,
    cast=bool
)
