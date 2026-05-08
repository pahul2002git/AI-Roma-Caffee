import os

class Config:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    INSTANCE_DIR = os.path.join(BASE_DIR, 'instance')
    DB_PATH = os.path.join(INSTANCE_DIR, 'air_roma_cafe.db')

    SECRET_KEY = os.environ.get('SECRET_KEY') or 'air-roma-cafe-secret-key'
    # Always use this project's instance DB unless DATABASE_URL is explicitly set.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f"sqlite:///{DB_PATH}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
