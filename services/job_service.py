from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.crud import (
    create_job,
    get_all_jobs,
    get_job_by_id,
    update_job_status,
    delete_job
)

from app.schemas import JobCreate


def create_new_job_service(
    db: Session,
    job: JobCreate
):
    return create_job(
        db=db,
        job=job
    )


def get_all_jobs_service(
    db: Session
):
    return get_all_jobs(db)


def get_job_by_id_service(
    db: Session,
    job_id: int
):
    return get_job_by_id(
        db=db,
        job_id=job_id
    )


def change_job_status_service(
    db: Session,
    job_id: int,
    status: str
):

    job = get_job_by_id(
        db=db,
        job_id=job_id
    )

    if not job:
        return None

    current_status = job.status

    valid_transitions = {
        "PENDING": ["RUNNING"],
        "RUNNING": ["COMPLETED", "FAILED"],
        "COMPLETED": [],
        "FAILED": []
    }

    if status not in valid_transitions[current_status]:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot change status from {current_status} to {status}"
        )

    return update_job_status(
        db=db,
        job_id=job_id,
        status=status
    )


def delete_job_service(
    db: Session,
    job_id: int
):
    return delete_job(
        db=db,
        job_id=job_id
    )