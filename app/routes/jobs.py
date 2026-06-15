from typing import List

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas import JobCreate
from app.schemas import JobResponse
from app.schemas import JobStatusUpdate

from app.crud import create_job
from app.crud import get_all_jobs
from app.crud import get_job_by_id
from app.crud import update_job_status
from app.crud import delete_job
from app.crud import get_report_path


router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)


@router.post(
    "",
    response_model=JobResponse,
    status_code=201
)
def create_new_job(
    job: JobCreate,
    db: Session = Depends(get_db)
):

    return create_job(
        db=db,
        job=job
    )


@router.get(
    "",
    response_model=List[JobResponse]
)
def fetch_all_jobs(
    db: Session = Depends(get_db)
):

    return get_all_jobs(db)


@router.get(
    "/{job_id}",
    response_model=JobResponse
)
def fetch_job_by_id(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = get_job_by_id(
        db=db,
        job_id=job_id
    )

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job


@router.put(
    "/{job_id}/status",
    response_model=JobResponse
)
def change_job_status(
    job_id: int,
    status_update: JobStatusUpdate,
    db: Session = Depends(get_db)
):

    job = update_job_status(
        db=db,
        job_id=job_id,
        status=status_update.status.value
    )

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job


@router.delete(
    "/{job_id}",
    status_code=204
)
def remove_job(
    job_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_job(
        db=db,
        job_id=job_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )


@router.get("/{job_id}/report")
def download_report(
    job_id: int,
    db: Session = Depends(get_db)
):

    report_path = get_report_path(
        db=db,
        job_id=job_id
    )

    if not report_path:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return FileResponse(
        path=report_path,
        filename=report_path.split("\\")[-1],
        media_type="text/csv"
    )