from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CourseGenerateRequest, CourseResponse, CourseContentResponse
from app.services.course_service import create_course, get_course, get_course_content

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/generate", response_model=CourseResponse)
def generate_course(payload: CourseGenerateRequest, db: Session = Depends(get_db)):
    course, _ = create_course(db, payload)
    return course


@router.get("/{course_id}", response_model=CourseResponse)
def show_course(course_id: int, db: Session = Depends(get_db)):
    course = get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.get("/{course_id}/content", response_model=CourseContentResponse)
def show_course_content(course_id: int, db: Session = Depends(get_db)):
    course = get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    content = get_course_content(db, course_id)
    return {
        "id": course.id,
        "title": course.title,
        "content": content,
    }