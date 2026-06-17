from pydantic import BaseModel

class JobCreateResponse(BaseModel):
    job_id: str
    status: str
    from typing import Optional

class JobStatusResponse(BaseModel):
    job_id: str
    status: str

    summary: Optional[dict] = None
    from datetime import datetime

class JobListResponse(BaseModel):
    id: str

    filename: str

    status: str

    row_count_raw: int

    created_at: datetime