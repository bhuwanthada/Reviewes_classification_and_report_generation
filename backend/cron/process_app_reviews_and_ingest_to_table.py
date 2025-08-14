import sqlite3
import random
from datetime import datetime, timedelta
from backend.database.db_connection import get_connection
from backend.logger_module import setup_logger
import logging
setup_logger()
_logger = logging.getLogger()



def mock_playstore_api_call(app_name, date_str):
    """
    Mocks the Play Store API call, returning a list of fake reviews for a given date.
    """
    topics = [
        "Delivery issue",
        "Food stale",
        "Delivery partner rude",
        "Maps not working properly",
        "Instamart should be open all night",
        "Bring back 10 minute bolt delivery",
    ]
    reviews = []
    num_reviews = random.randint(50, 150)
    for _ in range(num_reviews):
        review_topic = random.choice(topics)
        review_text = f"This is a review about a {review_topic.lower()}."
        reviews.append({"app_name": app_name, "review_text": review_text, "review_date": date_str})
    return reviews


def ingest_daily_data(app_name, target_date, conn):
    """
    Mocks daily data ingestion and stores it in the database.
    """
    cursor = conn.cursor()

    reviews = mock_playstore_api_call(app_name, target_date.strftime("%Y-%m-%d"))
    for review in reviews:
        # For simplicity, we'll assign topics directly for mocked data
        # In the actual agent, topic detection would happen here
        cursor.execute("INSERT INTO app_reviews (app_name, review_text, review_date) VALUES (?, ?, ?)",
                       (review['app_name'], review['review_text'], review['review_date']))

    conn.commit()

def seed_topics():
    """
    Seeds the initial topics into the topics table.
    """

    cursor = conn.cursor()
    seed_topics_list = [
        "Delivery issue",
        "Food stale",
        "Delivery partner rude",
        "Maps not working properly",
        "Instamart should be open all night",
        "Bring back 10 minute bolt delivery"
    ]
    for topic in seed_topics_list:
        try:
            cursor.execute("INSERT INTO topics (topic_name, created_date) VALUES (?, ?)",
                           (topic, datetime.now().strftime("%Y-%m-%d")))
        except sqlite3.IntegrityError:
            _logger.info(f"Topic '{topic}' already exists.")
    conn.commit()


if __name__ == '__main__':
    conn = get_connection()
    # seed_topics()
    # Ingest data for the last 31 days to populate the database
    for i in range(31):
        ingest_daily_data("swiggy", datetime.now() - timedelta(days=i), conn)
        _logger.info(f"data ingestion completed for day-{i+1}.")
        cursor = conn.cursor()
        cursor.execute("select * from app_reviews;")
        result = cursor.fetchall()
        for res in result:
            _logger.info(f"res: {res}")

    conn.close()
    _logger.info("Initial data ingestion complete.")