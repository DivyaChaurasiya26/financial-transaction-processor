import json
import uuid

from app.models.transaction import Transaction
from app.models.job_summary import JobSummary

from app.services.llm import generate_narrative_summary


def create_job_summary(
    db,
    job_id
):

    transactions = (
        db.query(Transaction)
        .filter(
            Transaction.job_id == job_id
        )
        .all()
    )

    total_inr = sum(
        t.amount
        for t in transactions
        if t.currency == "INR"
    )

    total_usd = sum(
        t.amount
        for t in transactions
        if t.currency == "USD"
    )

    anomaly_count = sum(
        1
        for t in transactions
        if t.is_anomaly
    )

    merchant_totals = {}

    for t in transactions:

        merchant_totals[t.merchant] = (
            merchant_totals.get(
                t.merchant,
                0
            ) + 1
        )

    top_merchants = sorted(
        merchant_totals.items(),
        key=lambda x: x[1],
        reverse=True
    )[:3]

    try:

        llm_summary = (
            generate_narrative_summary(
                total_inr,
                total_usd,
                anomaly_count,
                top_merchants
            )
        )

    except Exception as e:

        print(
            "SUMMARY LLM FAILED:",
            repr(e)
        )

        llm_summary = {
            "narrative":
            "Summary generation unavailable",

            "risk_level":
            "medium"
        }

    summary = JobSummary(
        id=str(uuid.uuid4()),
        job_id=job_id,
        total_spend_inr=total_inr,
        total_spend_usd=total_usd,
        anomaly_count=anomaly_count,
        top_merchants=[
            merchant
            for merchant, _
            in top_merchants
        ],
        narrative=llm_summary["narrative"],
        risk_level=llm_summary["risk_level"]
    )

    db.add(summary)
    db.commit()