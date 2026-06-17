# Financial Transaction Processor

## Overview

Financial Transaction Processor is a backend system built using FastAPI, PostgreSQL, Redis, Celery, and Docker.

The system accepts CSV transaction files, processes them asynchronously, detects anomalies, categorizes transactions, generates spending summaries, and exposes REST APIs for monitoring and retrieving results.

### Features

* CSV transaction upload
* Asynchronous background processing using Celery
* Transaction cleaning and validation
* Anomaly detection
* Transaction categorization
* AI-powered category enrichment using Gemini
* Spend aggregation and summary generation
* Job status tracking
* Dockerized deployment
* REST API with Swagger documentation

---

## Tech Stack

### Backend

* Python
* FastAPI

### Database

* PostgreSQL

### Queue & Background Processing

* Redis
* Celery

### Data Processing

* Pandas

### AI Integration

* Google Gemini API

### Containerization

* Docker
* Docker Compose

---

## Project Structure

```text
financial-transaction-processor/
│
├── app/
│   ├── api/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── workers/
│   └── main.py
│
├── uploads/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md
└── transactions_sample.csv
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/finance_db
REDIS_URL=redis://redis:6379/0
GEMINI_API_KEY=your_gemini_api_key
```

---

## Running the Project

### Clone Repository

```bash
git clone <your-repository-url>
cd financial-transaction-processor
```

### Start Services

```bash
docker compose up --build
```

Services started:

* FastAPI API Server
* PostgreSQL
* Redis
* Celery Worker

---

## API Documentation

Swagger UI:

```text
http://localhost:8000/docs
```

---

## API Endpoints

### Health Check

#### Request

```http
GET /health
```

#### Response

```json
{
  "status": "healthy"
}
```

---

### Upload CSV

#### Request

```http
POST /jobs/upload
```

Upload a CSV file using multipart/form-data.

#### Example cURL

```bash
curl -X POST \
  "http://localhost:8000/jobs/upload" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@transactions_sample.csv"
```

#### Response

```json
{
  "job_id": "12345678-abcd-1234-abcd-1234567890ab",
  "status": "pending"
}
```

---

### Check Job Status

#### Request

```http
GET /jobs/{job_id}/status
```

#### Example

```bash
curl "http://localhost:8000/jobs/12345678-abcd-1234-abcd-1234567890ab/status"
```

#### Response

```json
{
  "job_id": "12345678-abcd-1234-abcd-1234567890ab",
  "status": "completed",
  "summary": {
    "anomaly_count": 5,
    "risk_level": "medium"
  }
}
```

---

### Get Processing Results

#### Request

```http
GET /jobs/{job_id}/results
```

#### Example

```bash
curl "http://localhost:8000/jobs/12345678-abcd-1234-abcd-1234567890ab/results"
```

#### Response

```json
{
  "transactions": [],
  "anomalies": [],
  "category_breakdown": {},
  "summary": {
    "total_spend_inr": 150000,
    "total_spend_usd": 500,
    "anomaly_count": 5,
    "top_merchants": [
      "Amazon",
      "Uber",
      "Netflix"
    ],
    "narrative": "Most spending occurred in shopping and food categories.",
    "risk_level": "medium"
  }
}
```

---

### List Jobs

#### Request

```http
GET /jobs
```

#### Example

```bash
curl "http://localhost:8000/jobs"
```

#### Response

```json
[
  {
    "id": "12345678-abcd-1234-abcd-1234567890ab",
    "filename": "transactions.csv",
    "status": "completed",
    "row_count_raw": 104,
    "created_at": "2026-06-17T08:40:32"
  }
]
```

---

## Processing Flow

1. User uploads a CSV file.
2. A job record is created in PostgreSQL.
3. Celery receives the processing task.
4. Transaction data is cleaned and validated.
5. Anomalies are detected.
6. Transactions are stored in PostgreSQL.
7. Gemini categorizes uncategorized transactions.
8. Spend summaries are generated.
9. Job status is updated.
10. Results become available through API endpoints.

---

## Database Tables

### jobs

Stores processing job metadata.

### transactions

Stores processed transaction records.

### job_summaries

Stores aggregated spend summaries and risk assessment.

---

## Example Workflow

### Upload File

```bash
curl -X POST \
  "http://localhost:8000/jobs/upload" \
  -F "file=@transactions_sample.csv"
```

### Check Status

```bash
curl "http://localhost:8000/jobs/<job_id>/status"
```

### Get Results

```bash
curl "http://localhost:8000/jobs/<job_id>/results"
```

---

## Future Improvements

* JWT Authentication
* Multi-user support
* Advanced anomaly detection models
* Dashboard UI
* Real-time job updates using WebSockets
* Migration to latest Gemini SDK
* Cloud deployment using AWS or GCP

---

## Author

Divya Chaurasiya

Financial Transaction Processor – Backend Engineering Assignment
