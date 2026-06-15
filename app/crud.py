from sqlalchemy.orm import Session

from app.models import Job
from app.schemas import JobCreate

from app.logger import logger


def create_job(
    db: Session,
    job: JobCreate
):

    db_job = Job(
        job_name=job.job_name,
        description=job.description,
        scheduled_time=job.scheduled_time
    )

    db.add(db_job)

    db.commit()

    db.refresh(db_job)

    logger.info(
        f"Job Created | id={db_job.id} | name={db_job.job_name}"
    )

    return db_job


def get_all_jobs(
    db: Session
):

    return db.query(Job).all()


def get_job_by_id(
    db: Session,
    job_id: int
):

    return (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )


def update_job_status(
    db: Session,
    job_id: int,
    status: str
):

    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return None

    job.status = status

    db.commit()

    db.refresh(job)

    logger.info(
        f"Job Status Updated | id={job.id} | status={job.status}"
    )

    return job


def delete_job(
    db: Session,
    job_id: int
):

    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return False

    db.delete(job)

    db.commit()

    logger.info(
        f"Job Deleted | id={job_id}"
    )

    return True


def get_report_path(
    db: Session,
    job_id: int
):

    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return None

    return job.report_path