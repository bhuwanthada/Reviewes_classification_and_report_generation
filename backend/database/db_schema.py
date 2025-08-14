from backend.database.db_connection import get_connection
from backend.logger_module import setup_logger
import logging
setup_logger()
_logger = logging.getLogger()



def create_db_tables(conn):
    """
    Creates the necessary tables for the application.
    """
    cursor = conn.cursor()

    # Create topics table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_name TEXT UNIQUE,
            created_date TEXT
        )
    ''')

    # Create app_reviews table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS app_reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            app_name TEXT NOT NULL,
            review_text TEXT NOT NULL,
            review_date TEXT NOT NULL
        )
    ''')
    # Create report table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        app_name TEXT NOT NULL,
        target_date TEXT NOT NULL,
        report_data JSON, -- Store the JSON string of the report table
        created_at TEXT NOT NULL,
        UNIQUE(app_name, target_date)
        )
    ''')
    conn.commit()
    conn.close()


if __name__ == '__main__':
    conn = get_connection()
    create_db_tables(conn)
    _logger.info("Database tables created successfully!")
