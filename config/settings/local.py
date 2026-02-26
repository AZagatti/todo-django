from .base import *  # noqa: F401, F403

DEBUG = True

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql_psycopg2",
        "NAME": "todo_db",
        "USER": "todo_user",
        "PASSWORD": "todo_pass",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
