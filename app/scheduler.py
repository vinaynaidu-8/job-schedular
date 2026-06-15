from datetime import datetime
from pathlib import Path
import csv

from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Job
from app.logger import logger


REPORTS_DIR = Path("reports")


def generate_csv_report(job: Job):

    REPORTS_DIR.mkdir(exist_ok=True)

    file_path = REPORTS_DIR / f"report_{job.id}.csv"

    with open(
        file_path,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as csv_file:

        writer = csv.writer(csv_file)

        writer.writerow(
            [
                "Job ID",
                "Job Name",
                "Description",
                "Status"
            ]
        )

        writer.writerow(
            [
                job.id,
                job.job_name,
                job.description,
                "COMPLETED"
            ]
        )

    return str(file_path)


def process_pending_jobs():

    db: Session = SessionLocal()

    try:

        pending_jobs = (
            db.query(Job)
            .filter(Job.status == "PENDING")
            .all()
        )

        now = datetime.now().astimezone()

        for job in pending_jobs:

            if (
                job.scheduled_time
                and job.scheduled_time <= now
            ):

                logger.info(
                    f"Job Started | id={job.id}"
                )

                job.status = "RUNNING"

                db.commit()

                report_path = generate_csv_report(
                    job
                )

                job.report_path = report_path

                job.status = "COMPLETED"

                db.commit()

                logger.info(
                    f"Job Completed | id={job.id}"
                )

    finally:

        db.close()
        