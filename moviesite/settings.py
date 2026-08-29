"""
تنظیمات پروژه moviesite.

معماری پروژه:
- movies : اپ اصلی جنگو (دامنه‌ی فیلم‌ها) با لایه‌های repository / service / dto
- accounts : اپ احراز هویت (ثبت‌نام و ورود) با همون معماری لایه‌ای
- frontend/ : یک پوشه‌ی کاملاً جدا و استاتیک (HTML/CSS/JS خام) که با API صحبت می‌کنه
  و هیچ وابستگی‌ای به تمپلیت‌های جنگو نداره (سرو می‌شه با یه سرور استاتیک ساده،
  نه با خود جنگو). به همین خاطر CORS فعاله.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# --- امنیت (فقط برای محیط توسعه/development) ---
SECRET_KEY = 'django-insecure-change-this-key-in-production-9f8a7d6c5b4e3f2a1'
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # کتابخانه‌های شخص ثالث
    'rest_framework',
    'rest_framework.authtoken',
    'corsheaders',

    # اپ‌های خود پروژه
    'movies',
    'accounts',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # باید قبل از CommonMiddleware باشه
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'moviesite.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,  # هر اپ از پوشه‌ی templates/ خودش تمپلیت پیدا می‌کنه
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'moviesite.wsgi.application'

# --- دیتابیس: SQLite ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'fa-ir'
TIME_ZONE = 'Asia/Tehran'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# --- Django REST Framework ---
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}

# --- CORS ---
# فرانت‌اند به‌صورت کاملاً جدا (مثلاً با لایو‌سرور روی پورت 5500) اجرا می‌شه،
# پس باید به بک‌اند (پورت 8000) اجازه‌ی درخواست بدیم.
CORS_ALLOW_ALL_ORIGINS = True
