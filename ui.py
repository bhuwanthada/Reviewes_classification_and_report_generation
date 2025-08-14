import streamlit as st
import requests
import pandas as pd
import json
from datetime import date
import streamlit.components.v1 as components


def get_report(app_name, target_date):
    """
    Calls the backend API to generate a report using a POST request.
    Returns the JSON response from the API.
    """
    url = "http://127.0.0.1:8000/api/generate-report/"

    payload = {
        "app_name": app_name,
        "target_date": target_date.strftime("%Y-%m-%d")
    }

    headers = {
        "accept": "application/json",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        response.raise_for_status()  # This will raise an exception for HTTP error codes
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to the API: {e}")
        return None



st.title("Report Generator")
st.write("Enter the application name and a target date to generate a 30-day report.")


app_name = st.text_input("Enter App Name", "swiggy")
target_date = st.date_input("Select Target Date", date.today())

if st.button("Generate Report"):
    if not app_name:
        st.warning("Please enter an App Name.")
    else:
        with st.spinner("Processing request..."):
            api_response = get_report(app_name, target_date)

            if api_response:
                st.success(f"Status: {api_response.get('message', 'Success')}")

                if "report_path" in api_response and "chart_path" in api_response:

                    # --- Displaying the chart ---
                    st.header("Interactive Chart")
                    try:
                        with open(api_response["chart_path"], "r", encoding="utf-8") as f:
                            chart_html = f.read()
                        components.html(chart_html, height=500, scrolling=True)

                    except FileNotFoundError:
                        st.error(f"Chart file not found at the specified path: {api_response['chart_path']}")
                    except Exception as e:
                        st.error(f"An error occurred while loading the chart: {e}")


                    st.header("Report Data")
                    try:
                        report_df = pd.read_csv(api_response["report_path"])
                        st.dataframe(report_df)
                    except FileNotFoundError:
                        st.error(f"Report file not found at the specified path: {api_response['report_path']}")
                    except pd.errors.EmptyDataError:
                        st.warning("Report file is empty or has no data.")
                    except Exception as e:
                        st.error(f"An error occurred while loading the report data: {e}")
                else:
                    st.error("Unexpected API response format. Missing 'report_path' or 'chart_path'.")