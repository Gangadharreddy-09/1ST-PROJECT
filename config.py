import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DATABASE_PATH = os.path.join(BASE_DIR, "hospital.db")

SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "change-this-development-key"
)