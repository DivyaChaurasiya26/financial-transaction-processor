from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import ForeignKey
from sqlalchemy import JSON
from sqlalchemy import Text

from sqlalchemy.orm import relationship

from app.db.base import Base

class JobSummary(Base):
    __tablename__ = "job_summaries"

    id = Column(String, primary_key=True)

    job_id = Column(
        String,
        ForeignKey("jobs.id")
    )

    total_spend_inr = Column(Float)

    total_spend_usd = Column(Float)

    anomaly_count = Column(Integer)

    top_merchants = Column(JSON)

    narrative = Column(Text)

    risk_level = Column(String)

    job = relationship(
        "Job",
        back_populates="summary"
    )