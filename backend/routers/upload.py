from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import User
from utils.auth import require_admin
from utils.cos import upload_bytes, generate_object_key

router = APIRouter(prefix="/api/upload", tags=["文件上传"], dependencies=[Depends(require_admin)])


@router.post("")
def upload_image(file: UploadFile = File(...)):
    """上传单张图片到 COS"""
    data = file.file.read()
    key = generate_object_key("uploads", file.filename or "unknown.jpg")
    content_type = file.content_type or "image/jpeg"
    url = upload_bytes(key, data, content_type)
    return {"url": url, "key": key}


@router.post("/batch")
def upload_images(files: list[UploadFile] = File(...)):
    """批量上传图片到 COS"""
    results = []
    for file in files:
        data = file.file.read()
        key = generate_object_key("uploads", file.filename or "unknown.jpg")
        content_type = file.content_type or "image/jpeg"
        url = upload_bytes(key, data, content_type)
        results.append({"filename": file.filename, "url": url, "key": key})
    return {"count": len(results), "files": results}
