class Config:
    SECRET_KEY = 'devkey123'  # Replace with environment variable in production
    SQLALCHEMY_DATABASE_URI = 'sqlite:///users.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
    TESTING = True
