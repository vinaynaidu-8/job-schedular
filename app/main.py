from contextlib import asynccontextmanager

from fastapi import FastAPI

from apscheduler.schedulers.background import BackgroundScheduler

from app.routes.jobs import router as jobs_router
from app.scheduler import process_pending_jobs


scheduler = BackgroundScheduler()


@asynccontextmanager
async def lifespan(app: FastAPI):

    scheduler.add_job(
        process_pending_jobs,
        "interval",
        seconds=10
    )

    scheduler.start()

    print("Scheduler Started")

    yield

    scheduler.shutdown()

    print("Scheduler Stopped")


app = FastAPI(
    title="Job Scheduler API",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(jobs_router)


@app.get("/")
def home():

    return {
        "message": "Job Scheduler API Running"
    }