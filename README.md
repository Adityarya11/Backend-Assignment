# Background Task Processing System

A production-ready asynchronous task processing system built with Celery, Redis, FastAPI, and Flower.

## 🏗️ Architecture

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   FastAPI   │─────▶│    Redis    │◀─────│   Celery    │
│     API     │      │   Broker    │      │   Worker    │
└─────────────┘      └─────────────┘      └─────────────┘
                            │
                            ▼
                     ┌─────────────┐
                     │   Flower    │
                     │  Dashboard  │
                     └─────────────┘
```

## 🚀 Features

- **Asynchronous Task Processing**: Non-blocking background job execution
- **Real-time Monitoring**: Flower dashboard for task tracking
- **Containerized Deployment**: Docker & Docker Compose orchestration
- **RESTful API**: FastAPI endpoints for task triggering
- **Multiple Task Types**: Email, Image Processing, Report Generation

## 📋 Prerequisites

- Docker (version 20.10+)
- Docker Compose (version 2.0+)

## 🛠️ Installation & Setup

1. **Clone the repository**

```bash
   git clone <your-repo-url>
   cd backend-assignment
```

2. **Build and run with Docker Compose**

```bash
   docker-compose up --build
```

3. **Access the services**
   - **API Documentation**: http://localhost:8000/docs
   - **Flower Dashboard**: http://localhost:5555
   - **API Root**: http://localhost:8000

## 📡 API Endpoints

### 1. Send Email Task

```bash
POST /send-email?email=user@example.com
```

### 2. Process Image Task

```bash
POST /process-image?image_name=photo.jpg
```

### 3. Generate Report Task

```bash
POST /generate-report?report_type=sales
```

## 🔍 Monitoring Tasks

1. Navigate to http://localhost:5555
2. Click on "Tasks" tab
3. View real-time task execution status
4. Click on any task UUID to see detailed results

## 🧪 Testing

### Using Swagger UI (Recommended)

1. Open http://localhost:8000/docs
2. Click on any endpoint
3. Click "Try it out"
4. Enter parameters and execute
5. Check response for `task_id`
6. Monitor in Flower dashboard

### Using cURL

```bash
# Send email task
curl -X POST "http://localhost:8000/send-email?email=test@example.com"

# Process image task
curl -X POST "http://localhost:8000/process-image?image_name=sample.png"

# Generate report task
curl -X POST "http://localhost:8000/generate-report?report_type=monthly"
```

## 🐳 Docker Services

| Service | Container Name | Port | Purpose        |
| ------- | -------------- | ---- | -------------- |
| Redis   | redis-broker   | 6379 | Message broker |
| FastAPI | fastapi-app    | 8000 | REST API       |
| Celery  | celery-worker  | -    | Task processor |
| Flower  | flower-monitor | 5555 | Monitoring UI  |

## 📊 Task Execution Flow

1. Client sends POST request to API endpoint
2. FastAPI receives request and queues task in Redis
3. Celery worker picks up task from Redis queue
4. Worker executes task (simulated with time.sleep)
5. Result is stored back in Redis
6. Flower displays task status in real-time

## 🛑 Stopping the Application

```bash
docker-compose down
```

To remove volumes as well:

```bash
docker-compose down -v
```

## 📝 Project Structure

```
backend-assignment/
├── app/
│   ├── main.py              # FastAPI application
│   ├── tasks.py             # Celery tasks
│   └── requirements.txt     # Python dependencies
├── Dockerfile               # Container definition
├── docker-compose.yml       # Orchestration config
└── README.md               # Documentation
```

## 🔧 Technologies Used

- **FastAPI**: Modern Python web framework
- **Celery**: Distributed task queue
- **Redis**: In-memory message broker
- **Flower**: Celery monitoring tool
- **Docker**: Containerization
- **Docker Compose**: Multi-container orchestration
