from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import Text

from sqlalchemy.orm import relationship

from app.db.base import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True)

    filename = Column(String)
    file_path = Column(String)
    status = Column(String)

    row_count_raw = Column(Integer, default=0)

    row_count_clean = Column(Integer, default=0)

    created_at = Column(DateTime)

    completed_at = Column(DateTime)

    error_message = Column(Text, nullable=True)

    transactions = relationship(
        "Transaction",
        back_populates="job"
    )

    summary = relationship(
        "JobSummary",
        back_populates="job",
        uselist=False
    )