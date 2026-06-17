import uuid
from app.models.transaction import Transaction
from app.models.transaction import Transaction
def save_transactions(
    db,
    job_id,
    df
):

    for _, row in df.iterrows():

        transaction = Transaction(

            id=str(uuid.uuid4()),

            job_id=job_id,

            txn_id=str(
                row.get("txn_id", "")
            ),

            date=row["date"],

            merchant=str(
                row["merchant"]
            ),

            amount=float(
                row["amount"]
            ),

            currency=str(
                row["currency"]
            ),

            status=str(
                row["status"]
            ),

            category=str(
                row["category"]
            ),

            account_id=str(
                row["account_id"]
            ),

            notes=str(
                row.get("notes", "")
            ),

            is_anomaly=bool(
                row["is_anomaly"]
            ),

            anomaly_reason=str(
                row["anomaly_reason"]
            )
        )

        db.add(transaction)

    db.commit()
def get_uncategorised_transactions(
    db,
    job_id
):

    return (
        db.query(Transaction)
        .filter(
            Transaction.job_id == job_id,
            Transaction.category == "Uncategorised"
        )
        .all()
    )
def update_llm_categories(
    db,
    results
):

    for item in results:

        txn_id = item.get("txn_id")

        category = item.get(
            "category",
            "Other"
        )

        transaction = (
            db.query(Transaction)
            .filter(
                Transaction.txn_id == txn_id
            )
            .first()
        )

        if transaction:

            transaction.llm_category = category

    db.commit()