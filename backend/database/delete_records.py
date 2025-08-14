import sqlite3
import os
from constant import DB_NAME
from backend.database.db_connection import get_connection


conn = get_connection()

def execute_query():
    cursor = conn.cursor()
    cursor.execute("delete from topics;")
    # cursor.execute("select * from reports;")
    # cursor.execute("delete from app_reviews;")
    # cursor.execute("SELECT * FROM app_reviews WHERE app_name = 'Swiggy' AND review_date = '2025-07-15'")
    # cursor.execute("SELECT id, topic_name FROM topics")
    res = cursor.fetchall()
    result = list(element for element in res)
    conn.commit()
    conn.close()
    # return "records deleted."
    return result
message = execute_query()
print(message)