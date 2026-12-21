from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.job import JobCreate, JobUpdate, JobResponse
from app.services.job_service import (
    create_job,
    get_all_jobs,
    get_job_by_id,
    update_job,
    delete_job,
)

router = APIRouter(prefix="/api/jobs", tags=["Jobs"])


# Only recruiters can create jobs
@router.post("/", response_model=JobResponse)
def create_new_job(
    job_data: JobCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("recruiter")),
):
    return create_job(db, job_data, current_user.id)


# All authenticated users can view jobs
@router.get("/", response_model=list[JobResponse])
def read_all_jobs(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_all_jobs(db)


@router.get("/{job_id}", response_model=JobResponse)
def read_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    job = get_job_by_id(db, job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


# Only the recruiter who owns the job can update it
@router.put("/{job_id}", response_model=JobResponse)
def update_existing_job(
    job_id: int,
    job_data: JobUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("recruiter")),
):
    job = update_job(db, job_id, job_data, current_user.id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found or you do not own this job.",
        )

    return job


# Only the recruiter who owns the job can delete it
@router.delete("/{job_id}")
def remove_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("recruiter")),
):
    deleted = delete_job(db, job_id, current_user.id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Job not found or you do not own this job.",
        )

    return {"message": "Job deleted successfully"}