import uuid
import os
import shutil
import pandas as pd
from datetime import datetime
from app.workers.tasks import process_csv
from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.models.job import Job
from app.db.dependencies import get_db
from app.models.job_summary import JobSummary
from fastapi import Query
router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)

@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    job_id = str(uuid.uuid4())

    file_path = (
        f"uploads/{job_id}_{file.filename}"
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    df = pd.read_csv(file_path)

    row_count = len(df)

    job = Job(
        id=job_id,
        filename=file.filename,
        file_path=file_path,
        status="pending",
        row_count_raw=row_count,
        created_at=datetime.utcnow()
    )

    db.add(job)
    db.commit()
    print(f"SENDING TASK FOR JOB: {job_id}")

    result = process_csv.delay(job_id)

    print(f"TASK SENT. CELERY TASK ID: {result.id}")
    return {
        "job_id": job_id,
        "status": "pending"
    }
@router.get("/{job_id}/status")
def get_job_status(
    job_id: str,
    db: Session = Depends(get_db)
):

    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return {
            "error": "Job not found"
        }

    response = {
        "job_id": job.id,
        "status": job.status
    }

    if job.status == "completed":

        summary = (
            db.query(JobSummary)
            .filter(
                JobSummary.job_id == job.id
            )
            .first()
        )

        if summary:

            response["summary"] = {
                "anomaly_count":
                summary.anomaly_count,

                "risk_level":
                summary.risk_level
            }

    return response
@router.get("/{job_id}/results")
def get_results(
    job_id: str,
    db: Session = Depends(get_db)
):

    transactions = (
        db.query(Transaction)
        .filter(
            Transaction.job_id == job_id
        )
        .all()
    )

    summary = (
        db.query(JobSummary)
        .filter(
            JobSummary.job_id == job_id
        )
        .first()
    )

    anomalies = []

    for txn in transactions:

        if txn.is_anomaly:

            anomalies.append({
                "txn_id": txn.txn_id,
                "reason": txn.anomaly_reason
            })

    category_breakdown = {}

    for txn in transactions:

        category = (
            txn.llm_category
            or txn.category
        )

        category_breakdown[
            category
        ] = (
            category_breakdown.get(
                category,
                0
            ) + txn.amount
        )

    return {
        "transactions": [
            {
                "txn_id": t.txn_id,
                "merchant": t.merchant,
                "amount": t.amount,
                "currency": t.currency
            }
            for t in transactions
        ],

        "anomalies": anomalies,

        "category_breakdown":
        category_breakdown,

        "summary": None if summary is None else {
    "total_spend_inr": summary.total_spend_inr,
    "total_spend_usd": summary.total_spend_usd,
    "anomaly_count": summary.anomaly_count,
    "top_merchants": summary.top_merchants,
    "narrative": summary.narrative,
    "risk_level": summary.risk_level
}
    }
@router.get("/")
def list_jobs(
    status: str = Query(
        None
    ),
    db: Session = Depends(get_db)
):

    query = db.query(Job)

    if status:

        query = query.filter(
            Job.status == status
        )

    jobs = query.all()

    return [
        {
            "id": job.id,
            "filename": job.filename,
            "status": job.status,
            "row_count_raw":
            job.row_count_raw,
            "created_at":
            job.created_at
        }
        for job in jobs
    ]