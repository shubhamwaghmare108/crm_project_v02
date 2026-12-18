import pymysql
from config import DB_CONFIG


def get_db():
    """Return a new database connection using `DB_CONFIG`.

    This centralizes DB connection creation for the app and scripts.
    """
    return pymysql.connect(**DB_CONFIG)
