import logging
from typing import List, TypedDict, Optional
from langgraph.graph import StateGraph, END
from langchain_groq.chat_models import ChatGroq
from backend.agents_execution.tools_defination import (process_given_user_review_against_defined_topics,
                              process_given_user_review_and_generate_topic)

import os
import json

from dotenv import load_dotenv
from backend.logger_module import setup_logger
setup_logger()
_logger = logging.getLogger()
load_dotenv()


model = ChatGroq(
        temperature=0.0,
        model_name="llama3-8b-8192",
        api_key=os.getenv("GROQ_API", None)
    )


class AgentState(TypedDict):
    """
    Represents the state various parameters which is being required by system.
    """
    app_name: str
    user_review: str
    topics: Optional[List] | None
    selected_topic_for_user_review: str


def process_user_review_and_map_with_available_topics(state: AgentState):
    user_review = state.get("user_review")
    topics = state.get("topics")

    tool_data = {"user_suggestion": user_review,
                  "category_data": topics
                  }
    topic_selected_for_review = process_given_user_review_against_defined_topics(json.dumps(tool_data))
    state["selected_topic_for_user_review"] = topic_selected_for_review
    return state


def process_user_review_with_no_topic(state: AgentState):
    user_review = state.get("user_review")
    topic_wise_count_of_user_review = process_given_user_review_and_generate_topic(user_review)
    state["selected_topic_for_user_review"] = topic_wise_count_of_user_review
    return state


def process_user_review_to_map_with_new_topic(state: AgentState):
    user_review = state.get("user_review")
    topic_wise_count_of_user_review = process_given_user_review_and_generate_topic(user_review)
    state["selected_topic_for_user_review"] = topic_wise_count_of_user_review
    return state


def route_user_review(state: AgentState) -> str:
    _logger.info("---ROUTE USER REVIEW---")
    topics = state["topics"]
    if len(topics) > 0:
        _logger.info(f"Using available topics..")
        # topics exist simply means we can route request to normal agent to process.
        return "process_user_review_and_map_with_available_topics"
    if len(topics) == 0:
        _logger.info(f"Using no topic..")
        # topics not exist. This is first time execution. Hence, we need to pass this to agent which will
        # process the review, update table.
        return "process_user_review_with_no_topic"


def convert_new_topic_to_meaningful_name(state: AgentState) -> str:
    if state["selected_topic_for_user_review"] == "new_topic":
        _logger.info(f"new_topic detected. Need to map it to meaningful topic.")
        return "generate_meaningful_topic"
    return "end"



def compile_workflow():
    graph_builder = StateGraph(AgentState)

    graph_builder.add_node("process_user_review_and_map_with_available_topics",
                           process_user_review_and_map_with_available_topics)

    graph_builder.add_node("process_user_review_with_no_topic",
                           process_user_review_with_no_topic)

    graph_builder.add_node("process_user_review_to_map_with_new_topic",
                           process_user_review_to_map_with_new_topic)

    graph_builder.set_conditional_entry_point(route_user_review,
                                              {"process_user_review_with_no_topic":
                                                   "process_user_review_with_no_topic",
                                               "process_user_review_and_map_with_available_topics":
                                                   "process_user_review_and_map_with_available_topics"
                                               })

    graph_builder.add_conditional_edges("process_user_review_and_map_with_available_topics",
                                        convert_new_topic_to_meaningful_name,
                                        {"generate_meaningful_topic":
                                             "process_user_review_to_map_with_new_topic",
                                         "end":END})

    graph_builder.add_edge("process_user_review_with_no_topic", END)
    graph_builder.add_edge("process_user_review_and_map_with_available_topics", END)
    graph_builder.add_edge("process_user_review_to_map_with_new_topic", END)
    graph = graph_builder.compile()

    return graph
