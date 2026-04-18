from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import ExportResponse
from app.services.course_service import get_course, get_course_content
from app.services.scorm_service import export_scorm_package

router = APIRouter(prefix="/exports", tags=["Exports"])


@router.post("/{course_id}/scorm", response_model=ExportResponse)
def export_scorm(course_id: int, db: Session = Depends(get_db)):
    course = get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    content = get_course_content(db, course_id)
    file_path = export_scorm_package(course_id, content)

    return {
        "message": "SCORM package generated successfully",
        "file_path": file_path,
    }