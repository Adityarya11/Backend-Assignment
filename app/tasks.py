from celery import Celery
import time

# Configure Celery with Redis
celery_app = Celery(
    'worker',
    broker='redis://redis:6379/0',
    backend='redis://redis:6379/0'
)

# Configure Celery settings
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

@celery_app.task(name='send_email_task')
def send_email_task(email_address):
    """Simulates sending an email - takes 10 seconds"""
    print(f"Starting email send to {email_address}...")
    time.sleep(10)  # Simulate SMTP connection and sending
    result = f"Email successfully sent to {email_address}"
    print(result)
    return result

@celery_app.task(name='process_image_task')
def process_image_task(image_name):
    """Simulates image processing - takes 7 seconds"""
    print(f"Starting image processing for {image_name}...")
    time.sleep(7)  # Simulate image manipulation
    result = f"Image {image_name} processed successfully"
    print(result)
    return result

@celery_app.task(name='generate_report_task')
def generate_report_task(report_type):
    """Simulates report generation - takes 5 seconds"""
    print(f"Starting report generation for {report_type}...")
    time.sleep(5)  # Simulate data aggregation
    result = f"Report {report_type} generated successfully"
    print(result)
    return result