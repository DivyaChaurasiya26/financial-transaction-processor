from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Text

from sqlalchemy.orm import relationship

from app.db.base import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(String, primary_key=True)

    job_id = Column(
        String,
        ForeignKey("jobs.id")
    )

    txn_id = Column(String)

    date = Column(DateTime)

    merchant = Column(String)

    amount = Column(Float)

    currency = Column(String)

    status = Column(String)

    category = Column(String)

    account_id = Column(String)

    notes = Column(Text)

    is_anomaly = Column(
        Boolean,
        default=False
    )

    anomaly_reason = Column(Text)

    llm_category = Column(String)

    llm_failed = Column(
        Boolean,
        default=False
    )

    job = relationship(
        "Job",
        back_populates="transactions"
    )