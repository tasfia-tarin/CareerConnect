from sqlalchemy.orm import Session

from app.models.job import Job
from app.schemas.job import JobCreate, JobUpdate


def create_job(db: Session, job_data: JobCreate):
    job = Job(**job_data.model_dump())

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


def get_all_jobs(db: Session):
    return db.query(Job).order_by(Job.created_at.desc()).all()


def get_job_by_id(db: Session, job_id: int):
    return db.query(Job).filter(Job.id == job_id).first()


def update_job(db: Session, job_id: int, job_data: JobUpdate):
    job = get_job_by_id(db, job_id)

    if not job:
        return None

    update_data = job_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(job, key, value)

    db.commit()
    db.refresh(job)

    return job


def delete_job(db: Session, job_id: int):
    job = get_job_by_id(db, job_id)

    if not job:
        return False

    db.delete(job)
    db.commit()

    return True