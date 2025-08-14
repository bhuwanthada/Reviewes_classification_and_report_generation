import uvicorn
from fastapi import FastAPI
from backend.api_execution.api import router as generate_report_router

app = FastAPI(
    title="User Review Management System API",
    description="API for User Review Management System",
    version="1.0.0"
)

# Include routers
app.include_router(generate_report_router, prefix="/api/generate-report", tags=["ReportGeneration"])


@app.get("/")
def read_root():
    return {"message": "API for Review management system"}


if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)
