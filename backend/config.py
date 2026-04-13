import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'kanyaexplore-secret-2024')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        'mysql+pymysql://root:sandy566@localhost/kanyaexplore_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
