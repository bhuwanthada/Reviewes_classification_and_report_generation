import sqlite3
from constant import DB_NAME


def get_connection():
    connection = sqlite3.connect(f"..//{DB_NAME}")
    return connection
