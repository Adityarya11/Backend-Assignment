from fastapi import FastAPI
from tasks import send_email_task, process_image_task, generate_report_task

app = FastAPI(
    title="Background Task API",
    description="Asynchronous task processing using Celery, Redis, and Flower",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Background Task API is running",
        "endpoints": {
            "trigger_email": "/send-email",
            "trigger_image": "/process-image",
            "trigger_report": "/generate-report"
        },
        "monitoring": "Access Flower dashboard at http://localhost:5555"
    }

@app.post("/send-email")
def trigger_email(email: str):
    """Trigger background email sending task"""
    task = send_email_task.delay(email)  # This works because send_email_task is a Celery task
    return {
        "message": "Email task queued successfully",
        "task_id": task.id,
        "status": "PENDING",
        "monitor_url": f"http://localhost:5555/task/{task.id}"
    }

@app.post("/process-image")
def trigger_image_processing(image_name: str):
    """Trigger background image processing task"""
    task = process_image_task.delay(image_name)
    return {
        "message": "Image processing task queued successfully",
        "task_id": task.id,
        "status": "PENDING",
        "monitor_url": f"http://localhost:5555/task/{task.id}"
    }

@app.post("/generate-report")
def trigger_report_generation(report_type: str):
    """Trigger background report generation task"""
    task = generate_report_task.delay(report_type)
    return {
        "message": "Report generation task queued successfully",
        "task_id": task.id,
        "status": "PENDING",
        "monitor_url": f"http://localhost:5555/task/{task.id}"
    }