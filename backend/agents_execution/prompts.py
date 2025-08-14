from typing import List, Optional


def system_prompt():
    return """You are a senior advisor having decades of experience. 
    Your task is to process given user request and assist them with correct result. You have to follow the given instruction very carefully.
    Failure of that could lead serious consequences. make sure you align with given user instruction."""


def process_user_review_prompt(user_review: str, topics: Optional[List]):
    return f"""You have been provided with a user_review for an application and various topics.
    You have suggest that, provided user_review belongs to which topic category.
    Currently a user review can be mapped to one topic only. Provide only one topic which is best suited. 
    Hence do not provide multiple topic in which user review may fall. You have to provide only topic name. 
    Do not add any other information with it. Stick with given facts and do not hallucinate the answer. 
    Only provide topic name. Your topic name should contains limited word paraphrase which can be use by business user.
    If a user review do not match with any topic then return the topic as "new_topic". Do not create any topic with your own. 
    Also, you have to follow, given output format for your response. Adhere the response very strictly. 
    Failure to provide response against of that could lead severer implication 
    Stick with given facts and do not hallucinate the answer. Only provide topic name from user provided topics."                      
    "user_review: {user_review}\n"
    "topics: {topics}"
    "output format: <name_of_topic>"""


def process_user_review_prompt_with_no_topic(user_review: str):
    return f"""You have been provided with a user_review for an application."
                          f"You have to generate a topic for provided user_Review "
                          f"Currently a user review can be mapped to one topic only."
                          f"hence do not provide multiple topic in which user review may fall. "
                          f"provide only one topic which is best suited. 
                          f"You have to provide only topic name. Do not add any other information with it.
                          f"Stick with given facts and do not hallucinate the answer. Only provide topic name."
                          f"Your topic name should contains limited word paraphrase which can be use by business user."
                          f"Also, you have to follow, given output format for your response. Adhere the response with that only."
                          f"Failure to provide response against of that could lead severer implication"
                          Create your own topic which should be meaningful and have broder meaning"
                          i.e if similar review receive again then we can map to provided topic"
                          f"You can refer below topic for reference purpose. DO not use the given example."
                          f"You are free to choose or create a new topic as well. Topic should have meaning full name."
                          f"user_review: {user_review}\n"
                          f"output format: <name_of_topic>"
                          f"Delivery issue"
                          f"Food stale"
                          f"Delivery partner rude"
                          f"Maps not working properly"
                          f"Instamart should be open all night"
                          f"Bring back 10 minute bolt delivery"""
