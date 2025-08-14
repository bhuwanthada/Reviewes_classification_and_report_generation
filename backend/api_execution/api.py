import os
import logging
import sqlite3
from fastapi import HTTPException, APIRouter
from pydantic import BaseModel
from backend.agents_execution.agents import compile_workflow
from constant import DB_NAME
from backend.utils import generate_graph, generate_report, generate_thirty_days_prior_date
from backend.agents_execution.tools_defination import generate_color_code_for_given_data
from backend.logger_module import setup_logger

setup_logger()
_logger = logging.getLogger()
router = APIRouter()
graph = compile_workflow()
graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

class ReportRequest(BaseModel):
    app_name: str
    target_date: str  # YYYY-MM-DD



@router.post("/")
async def get_report(request: ReportRequest):
    """
    REST endpoint to generate the trend analysis report and chart.
    This is the main entry point for the user.
    """
    app_name = request.app_name
    target_date = request.target_date
    prior_date = generate_thirty_days_prior_date(target_date)

    report_file_path = f"output/report_{prior_date}_{target_date}.csv"
    graph_file_path = f"output/graph_{prior_date}_{target_date}.html"

    # Check if the files exist
    is_report_present = os.path.exists(report_file_path)
    is_graph_present = os.path.exists(graph_file_path)
    # 2. Serve cached data if available
    if is_report_present and is_graph_present:
        return {"message": "Request already exist.",
                "report_path": report_file_path,
                "chart_path": graph_file_path}
    else:
        # 3. If not cached, invoke the agent to process the data
        _logger.info("No cached data found. Starting agent workflow...")
        try:
            conn = sqlite3.connect(f"backend//{DB_NAME}")
            cursor = conn.cursor()
            cursor.execute("SELECT review_text FROM app_reviews WHERE review_date BETWEEN ? AND ? limit 20",
                           (prior_date, target_date))
            reviews_to_process = [row[0] for row in cursor.fetchall()]
            _logger.info(f"Total records: {len(reviews_to_process)}")
            if len(reviews_to_process) == 0:
                return {"message": "No data found. report generated and cached successfully!",
                        "report_table": "No report found.",
                        "chart_html": "No chart found."}
            master_data = {"data":{},"color_code": [], "app_name":app_name,
                           "target_end_date":target_date,
                           "target_st_date": prior_date}

            for review in reviews_to_process:
                cursor.execute("SELECT id, topic_name FROM topics")
                existing_topics = list(element[-1] for element in cursor.fetchall())


                if len(existing_topics) == 0:
                    existing_topics = []
                state = {
                    "app_name": app_name,
                    "user_review": review,
                    "topics": existing_topics,
                    "output": ""
                }
                # Run the graph for each review
                final_state = graph.invoke(state)
                selected_topic = final_state.get("selected_topic_for_user_review", None)
                if selected_topic in master_data["data"]:
                    master_data["data"][selected_topic]+=1
                else:
                    master_data["data"][selected_topic] = 1
            master_data["color_code"] = generate_color_code_for_given_data(master_data["data"])
            report_file_path = f"output/report_{prior_date}_{target_date}.csv"
            graph_file_path = f"output/graph_{prior_date}_{target_date}.html"
            if not os.path.exists(report_file_path):
                directory = os.path.dirname(report_file_path)
                if directory and not os.path.exists(directory):
                    os.makedirs(directory)
            generate_report(master_data["data"], report_file_path)
            generate_graph(master_data, graph_file_path)
            return {"message": "Request processed successfully.",
                        "report_path": report_file_path,
                        "chart_path": graph_file_path}
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"An error occurred during report generation: {str(e)}")
        finally:
            conn.close()
