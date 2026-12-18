import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration (read from environment with safe fallbacks)
DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", "S108108w"),
    "database": os.environ.get("DB_NAME", "crm_db"),
    "cursorclass": __import__("pymysql").cursors.DictCursor
}

# Secret key used by Flask sessions — prefer setting via environment
SECRET_KEY = os.environ.get("SECRET_KEY", "super_secret_key")
