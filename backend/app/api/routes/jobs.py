from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.utils.auth_dependency import get_current_user, get_db
from app.models import PrintJob, File, JobStatus, Priority, User
from app.schemas import PrintJobCreate, PrintJobOut
from app.services import job_service
import uuid

router = APIRouter(tags=["Print Jobs"])

@router.post("/", response_model=PrintJobOut)
def create_print_job(
    job_data: PrintJobCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new print job"""
    # Verify file exists and belongs to user
    file = db.query(File).filter(
        File.id == job_data.file_id,
        File.user_id == current_user.id,
        File.status == "active"
    ).first()

    if not file:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found or access denied"
        )

    # Validate priority
    try:
        priority_enum = Priority(job_data.priority)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid priority. Must be: low, medium, high, urgent"
        )

    # Create print job
    job = PrintJob(
        user_id=current_user.id,
        file_id=job_data.file_id,
        job_name=job_data.job_name,
        pages=job_data.pages,
        copies=job_data.copies,
        priority=priority_enum
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    # Queue the job for processing
    job_service.queue_job(job.id)

    return job

@router.get("/", response_model=List[PrintJobOut])
def list_user_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all print jobs for the current user"""
    jobs = db.query(PrintJob).filter(PrintJob.user_id == current_user.id).all()
    return jobs

@router.get("/{job_id}", response_model=PrintJobOut)
def get_job_details(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get details of a specific print job"""
    try:
        job_uuid = uuid.UUID(job_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid job ID format"
        )

    job = db.query(PrintJob).filter(
        PrintJob.id == job_uuid,
        PrintJob.user_id == current_user.id
    ).first()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    return job

@router.delete("/{job_id}")
def cancel_job(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cancel a pending print job"""
    try:
        job_uuid = uuid.UUID(job_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid job ID format"
        )

    job = db.query(PrintJob).filter(
        PrintJob.id == job_uuid,
        PrintJob.user_id == current_user.id
    ).first()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    if job.status not in [JobStatus.pending, JobStatus.processing]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Can only cancel pending or processing jobs"
        )

    job.status = JobStatus.cancelled
    db.commit()

    return {"message": "Job cancelled successfully"}

@router.get("/queue/status")
def get_queue_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get current queue status for user's jobs"""
    pending_jobs = db.query(PrintJob).filter(
        PrintJob.user_id == current_user.id,
        PrintJob.status == JobStatus.pending
    ).count()

    processing_jobs = db.query(PrintJob).filter(
        PrintJob.user_id == current_user.id,
        PrintJob.status == JobStatus.processing
    ).count()

    return {
        "pending_jobs": pending_jobs,
        "processing_jobs": processing_jobs,
        "total_active_jobs": pending_jobs + processing_jobs
    }