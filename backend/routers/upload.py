import os
import uuid
import shutil
from pathlib import Path
from typing import List, Optional
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from fastapi.responses import FileResponse
from pydantic import BaseModel

from config import settings

router = APIRouter(prefix="/api", tags=["upload"])

ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'webp', 'gif'}
MAX_FILE_SIZE = 50 * 1024 * 1024


class UploadResponse(BaseModel):
    success: bool
    filename: str
    original_name: str
    file_path: str
    file_size: int
    content_type: str


class BatchUploadResponse(BaseModel):
    success: bool
    files: List[UploadResponse]
    failed: List[dict]


def allowed_file(filename: str) -> bool:
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_file_extension(filename: str) -> str:
    return filename.rsplit('.', 1)[1].lower() if '.' in filename else 'jpg'


def generate_unique_filename(original_filename: str) -> str:
    ext = get_file_extension(original_filename)
    unique_id = uuid.uuid4().hex
    return f"{unique_id}.{ext}"


def save_upload_file(upload_file: UploadFile, target_dir: Path) -> Path:
    if upload_file.size and upload_file.size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size is {MAX_FILE_SIZE / 1024 / 1024}MB"
        )
    
    if not allowed_file(upload_file.filename or ""):
        raise HTTPException(
            status_code=400,
            detail=f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    unique_filename = generate_unique_filename(upload_file.filename or "image.jpg")
    file_path = target_dir / unique_filename
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    
    return file_path


@router.post("/upload", response_model=UploadResponse)
async def upload_single_file(file: UploadFile = File(...)):
    try:
        file_path = save_upload_file(file, settings.UPLOAD_DIR)
        
        return UploadResponse(
            success=True,
            filename=file_path.name,
            original_name=file.filename or "",
            file_path=str(file_path),
            file_size=file_path.stat().st_size,
            content_type=file.content_type or "image/jpeg"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.post("/upload/batch", response_model=BatchUploadResponse)
async def upload_multiple_files(files: List[UploadFile] = File(...)):
    successful = []
    failed = []
    
    for file in files:
        try:
            file_path = save_upload_file(file, settings.UPLOAD_DIR)
            successful.append(UploadResponse(
                success=True,
                filename=file_path.name,
                original_name=file.filename or "",
                file_path=str(file_path),
                file_size=file_path.stat().st_size,
                content_type=file.content_type or "image/jpeg"
            ))
        except Exception as e:
            failed.append({
                "filename": file.filename,
                "error": str(e)
            })
    
    return BatchUploadResponse(
        success=len(failed) == 0,
        files=successful,
        failed=failed
    )


@router.get("/uploads/{filename}")
async def get_uploaded_file(filename: str):
    file_path = settings.UPLOAD_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'jpg'
    media_type = f"image/{ext}" if ext in ['jpg', 'jpeg', 'png', 'gif', 'webp'] else "application/octet-stream"
    
    return FileResponse(
        path=str(file_path),
        media_type=media_type
    )


@router.delete("/uploads/{filename}")
async def delete_uploaded_file(filename: str):
    file_path = settings.UPLOAD_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        file_path.unlink()
        return {
            "success": True,
            "message": f"File '{filename}' deleted successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Delete failed: {str(e)}")


@router.get("/uploads")
async def list_uploaded_files():
    files = []
    for file_path in settings.UPLOAD_DIR.iterdir():
        if file_path.is_file() and allowed_file(file_path.name):
            stat = file_path.stat()
            files.append({
                "filename": file_path.name,
                "size": stat.st_size,
                "created_at": stat.st_ctime,
                "url": f"/api/uploads/{file_path.name}"
            })
    
    files.sort(key=lambda x: x['created_at'], reverse=True)
    
    return {
        "success": True,
        "count": len(files),
        "files": files
    }


@router.post("/upload/clear")
async def clear_all_uploads():
    deleted_count = 0
    for file_path in settings.UPLOAD_DIR.iterdir():
        if file_path.is_file():
            try:
                file_path.unlink()
                deleted_count += 1
            except Exception:
                pass
    
    return {
        "success": True,
        "message": f"Cleared {deleted_count} files",
        "deleted_count": deleted_count
    }
