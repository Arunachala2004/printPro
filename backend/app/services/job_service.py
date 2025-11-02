import os
from app.db import SessionLocal
from app.models import PrintJob, JobStatus
import uuid

# For now, we'll use a simple in-memory queue
# In production, this would integrate with RabbitMQ/Celery
job_queue = []

def queue_job(job_id: uuid.UUID):
    """Add job to processing queue"""
    job_queue.append(str(job_id))
    print(f"Job {job_id} queued for processing")

def process_next_job():
    """Process the next job in queue (would be called by Celery worker)"""
    if not job_queue:
        return None

    job_id = job_queue.pop(0)

    # Update job status in database
    db = SessionLocal()
    try:
        job = db.query(PrintJob).filter(PrintJob.id == uuid.UUID(job_id)).first()
        if job and job.status == JobStatus.pending:
            job.status = JobStatus.processing
            db.commit()
            print(f"Job {job_id} started processing")
            return job
    except Exception as e:
        print(f"Error processing job {job_id}: {e}")
    finally:
        db.close()

    return None

def complete_job(job_id: uuid.UUID, success: bool = True):
    """Mark job as completed or failed"""
    db = SessionLocal()
    try:
        job = db.query(PrintJob).filter(PrintJob.id == job_id).first()
        if job:
            job.status = JobStatus.completed if success else JobStatus.failed
            db.commit()
            print(f"Job {job_id} {'completed' if success else 'failed'}")
    except Exception as e:
        print(f"Error completing job {job_id}: {e}")
    finally:
        db.close()

def get_queue_length():
    """Get current queue length"""
    return len(job_queue)