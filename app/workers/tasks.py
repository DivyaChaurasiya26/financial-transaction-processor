from app.workers.celery_app import celery

from app.db.session import SessionLocal

from app.models.job import Job

from app.services.cleaner import clean_transactions
from app.services.anomaly import detect_anomalies
from app.services.summary import (
    create_job_summary
)
from app.services.transaction_service import (
    save_transactions,
    get_uncategorised_transactions,
    update_llm_categories
)

from app.services.llm import (
    classify_transactions_batch
)


@celery.task
def process_csv(job_id):
    print(f"CELERY TASK STARTED: {job_id}")
    db = SessionLocal()

    job = None

    try:

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if not job:
            return

        job.status = "processing"
        db.commit()

        # Cleaning
        df, raw_count, clean_count = clean_transactions(
            job.file_path
        )

        # Anomaly Detection
        df = detect_anomalies(df)

        # Update counts
        job.row_count_raw = raw_count
        job.row_count_clean = clean_count
        db.commit()

        # Save transactions
        save_transactions(
            db,
            job.id,
            df
        )

        # Find uncategorised transactions
        uncategorised = (
            get_uncategorised_transactions(
                db,
                job.id
            )
        )

        if uncategorised:

            payload = []

            for txn in uncategorised:

                payload.append(
                    {
                        "txn_id": txn.txn_id,
                        "merchant": txn.merchant,
                        "notes": txn.notes
                    }
                )

            try:

                result = (
                    classify_transactions_batch(
                        payload
                    )
                )

                update_llm_categories(
                    db,
                    result
                )

            except Exception:

                for txn in uncategorised:
                    txn.llm_failed = True

                db.commit()

        print(
            f"Processing {job_id}"
        )
        create_job_summary(
             db,
             job.id
        )
        job.status = "completed"

        db.commit()

    except Exception as e:

         print("FULL ERROR:", repr(e))

         if job:
             job.status = "failed"
             job.error_message = repr(e)
             db.commit()

    finally:

        db.close()