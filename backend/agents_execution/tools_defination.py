import logging
import sqlite3
from datetime import datetime

from langchain_core.tools import tool
from langchain_groq.chat_models import ChatGroq
from backend.agents_execution.prompts import (system_prompt,
                     process_user_review_prompt,
                     process_user_review_prompt_with_no_topic)
from constant import DB_NAME
from backend.logger_module import setup_logger

import os
import json

from dotenv import load_dotenv
setup_logger()
_logger = logging.getLogger()
load_dotenv()


model = ChatGroq(
        temperature=0.0,
        model_name="llama3-8b-8192",
        api_key=os.getenv("GROQ_API", None)
    )


def store_topic_into_table(topic_name: str):
    conn = sqlite3.connect(f"backend//{DB_NAME}")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO topics (topic_name, created_date) VALUES (?, ?)",
                       (topic_name, datetime.now().strftime("%Y-%m-%d")))
    except sqlite3.IntegrityError:
        _logger.info(f"Topic '{topic_name}' already exists.")
    finally:
        conn.commit()
        conn.close()


@tool
def process_given_user_review_against_defined_topics(processing_user_request: str) -> str:
    """This method used to map topic given user_review in str formats."""
    processing_user_request = json.loads(processing_user_request)
    user_review = processing_user_request["user_suggestion"]
    topics = processing_user_request["category_data"]
    messages = [("system", system_prompt()),("human", process_user_review_prompt(user_review, topics))]
    response = model.invoke(messages)
    topic_category = response.content.lower().strip().strip('"')
    return topic_category



@tool
def process_given_user_review_and_generate_topic(user_review: str) -> str:
    """This method used to generate topic and mapped it with given user_review in str format."""
    messages = [("system", system_prompt()),("human", process_user_review_prompt_with_no_topic(user_review))]
    response = model.invoke(messages)
    topic = response.content.lower().strip().strip('"')
    store_topic_into_table(topic)
    return topic


def generate_color_code_for_given_data(data_dict):
    messages = [("system", "You are a specialist person and your task is to assist user with it's query."),
                ("human", f"""You are an AI that generates a comma-separated list of unique color codes based on a provided dictionary.

            **Instructions:**
            
            1.  Analyze the provided dictionary.
            2.  For each key in the dictionary, generate a **unique hexadecimal color code**.
            3.  The color codes must be creative and distinct from each other.
            4.  Do not include any text, explanations, or formatting other than the comma-separated list of color codes.
            5.  Do not hallucinate or create any information that is not directly related to the task of generating the color codes for the given keys.
            6.  The final output must be a single string of color codes separated by commas, with no spaces.
            
            **Example Input:**
            dict("apple"=1, "banana"=2, "cherry"=3)
            
            **Example Output:**
            #FF5733,#FFE933,#C70039
            
            **Task:**
            Generate the color codes for the following dictionary:
            {data_dict} """)]

    response = model.invoke(messages)
    color_code = response.content.strip('"').strip("'").split(",")
    return color_code

