import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))


def resolve_database_uri():
    """Resolve the database URI to an absolute SQLite path when needed."""
    database_url = os.getenv('DATABASE_URL', f'sqlite:///{os.path.join(basedir, "instance", "app.db")}')
    if database_url.startswith('sqlite:///'):
        relative_path = database_url[len('sqlite:///'):]
        if relative_path and not os.path.isabs(relative_path):
            database_url = f'sqlite:///{os.path.join(basedir, relative_path)}'
    return database_url


class Config:
    """Application configuration for the AI Resume Analyzer project."""

    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    SQLALCHEMY_DATABASE_URI = resolve_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(basedir, 'uploads')
    REPORT_FOLDER = os.path.join(basedir, 'reports')
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

    WTF_CSRF_ENABLED = False
    REMEMBER_COOKIE_DURATION = 60 * 60 * 24 * 7  # 7 days
    REMEMBER_COOKIE_HTTPONLY = True
