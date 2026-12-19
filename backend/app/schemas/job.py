from datetime import datetime

from pydantic import BaseModel, ConfigDict


class JobCreate(BaseModel):
    title: str
    company: str
    location: str
    job_type: str
    description: str
    requirements: str | None = None
    salary: str | None = None


class JobUpdate(BaseModel):
    title: str | None = None
    company: str | None = None
    location: str | None = None
    job_type: str | None = None
    description: str | None = None
    requirements: str | None = None
    salary: str | None = None


class JobResponse(JobCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime