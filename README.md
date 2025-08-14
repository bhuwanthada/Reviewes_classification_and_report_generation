## Project Description
This project is mainly used to prepare the dashboard for business users, where they can understand what are the user experience
for given application in terms of positive and negative feedback. 
Also it shows that, what kind of the pattern and trend going on.

## Technical Description
backend: Python, Fastapi
LLM: Chatgroq
Agentic Framework: Lanchain, LangGraph
UI: Streamlit


## Steps to execute
1.1. Create your virtual env with command: ```python -m venv <venv_name>```
1.2. Goto groq website, create your account and get api key.
1.3. Create an .env file and keep api key with name: GROQ_API_KEY = <api_key>
2. Install all dependencies with command: ```pip install -r req.txt```
3. Spin up the backend server with command: ```uvicorn main:app --reload```
4. Spin up the UI server with command: ```streamlit run ui.py```
5. Goto Browser and select the app_name: **swiggy** and target_date: **2025-08-03** for demonstation purpose.
6. Sit back and have a cup of coffee while system process your request and generate a chart and report with various review topic.
7. If you are hitting same request multiple time. Don't worry. system will not hit LLM. It will pull up the result from stored location.

## Additional Note:
1. Please review the mermaid image of given agentic execution with name: 'graph.png'