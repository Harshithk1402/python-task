import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
SQLALCHEMY_DATABASE_URI = os.environ.get(
    "DATABASE_URL",
    f"sqlite:///{os.path.join(BASE_DIR,'court_fetcher.db')}"
)
SQLALCHEMY_TRACK_MODIFICATIONS = False
