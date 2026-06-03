import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'supersecurekey123')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'sqlite:///' + os.path.join(BASE_DIR, 'database', 'users.db')
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    NATIONALIZE_API_URL = 'https://api.nationalize.io'
    GENDER_MODEL_PATH = os.path.join(BASE_DIR, 'ml', 'gender_model.pkl')
    GENDER_VECTORIZER_PATH = os.path.join(BASE_DIR, 'ml', 'gender_vectorizer.pkl')
    EXPORT_FOLDER = os.path.join(BASE_DIR, 'exports')
    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'admin')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'Admin@123')
