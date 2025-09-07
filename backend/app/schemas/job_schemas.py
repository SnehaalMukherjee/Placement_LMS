from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JobBase(BaseModel):
    company: str
    role: str
    description: Optional[str] = None
    eligibility: Optional[str] = None
    deadline: datetime

class JobCreate(JobBase):
    pass

class Job(JobBase):
    job_id: int
    posted_by: int

    class Config:
        from_attributes = True 