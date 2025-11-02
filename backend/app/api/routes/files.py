from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.utils.auth_dependency import get_current_user, get_db
from app.models import File as FileModel, FileStatus
from app.services.storage_service import upload_to_s3, delete_from_s3
from app.schemas import FileOut
import uuid

router = APIRouter(tags=["Files"])

ALLOWED_MIME_TYPES = [
    "application/pdf",
    "image/jpeg",
    "image/png",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
]

@router.post("/upload", response_model=FileOut)
def upload_file(
    uploaded_file: UploadFile = File(...),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if uploaded_file.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    # Read file content to get size
    file_content = uploaded_file.file.read()
    file_size = len(file_content)

    # Reset file pointer
    uploaded_file.file.seek(0)

    # Generate unique key
    file_key = f"{current_user.id}/{uuid.uuid4()}_{uploaded_file.filename}"

    # Upload to S3
    file_url = upload_to_s3(uploaded_file.file, file_key)

    # Save metadata to DB
    file_record = FileModel(
        user_id=current_user.id,
        file_name=uploaded_file.filename,
        file_path=file_url,
        mime_type=uploaded_file.content_type,
        size=file_size
    )
    db.add(file_record)
    db.commit()
    db.refresh(file_record)

    return file_record

@router.get("/list", response_model=List[FileOut])
def list_files(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    files = db.query(FileModel).filter(
        FileModel.user_id == current_user.id,
        FileModel.status == FileStatus.active
    ).all()
    return files

@router.delete("/{file_id}")
def delete_file(
    file_id: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file_record = db.query(FileModel).filter(
        FileModel.id == file_id,
        FileModel.user_id == current_user.id
    ).first()
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")

    # Mark as deleted in DB
    file_record.status = FileStatus.deleted
    db.commit()

    # Optionally delete from S3
    # delete_from_s3(file_record.file_path.split('/')[-1])  # Extract key

    return {"message": "File deleted successfully"}