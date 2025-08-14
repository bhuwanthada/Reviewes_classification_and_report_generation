from datetime import datetime, timedelta
import pandas as pd
import plotly.graph_objects as go
from backend.logger_module import setup_logger
import logging
setup_logger()
_logger = logging.getLogger()


def generate_graph(data_dict, output_file_path):
    categories = list(data_dict['data'].keys())
    values = list(data_dict['data'].values())
    colors = data_dict['color_code']
    app_name = data_dict['app_name']
    start_date = data_dict['target_st_date']
    end_date = data_dict['target_end_date']


    # Create a plotly bar chart
    fig = go.Figure(
        data=[
            go.Bar(
                x=categories,
                y=values,
                marker_color=colors
            )
        ]
    )

    # Customize the chart layout
    fig.update_layout(
        title=f"Issues for {app_name.capitalize()} from {start_date} to {end_date}",
        xaxis_title="Issue Type",
        yaxis_title="Number of Issues",
        template="plotly_dark"
    )

    # Save the chart as an HTML file
    fig.write_html(output_file_path)


def generate_report(data_dict, output_file_path):
    df_dict = {}
    for key, val in data_dict.items():
        df_dict[key] = [val]
    df = pd.DataFrame(df_dict)
    df.to_csv(output_file_path, index=False)


def generate_thirty_days_prior_date(given_date_str):

    # Convert the string to a datetime object
    given_date = datetime.strptime(given_date_str, "%Y-%m-%d")

    # Calculate the date 30 days prior
    prior_date = given_date - timedelta(days=30)
    prior_date = datetime.strftime(prior_date, "%Y-%m-%d")

    return prior_date
