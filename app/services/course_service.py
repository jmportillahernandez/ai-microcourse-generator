import json
from sqlalchemy.orm import Session
from app.models import Course
from app.services.ai_service import generate_course_content


def create_course(db: Session, payload):
    content = generate_course_content(
        topic=payload.topic,
        audience=payload.audience,
        difficulty=payload.difficulty,
        language=payload.language,
        lessons_count=payload.lessons_count,
        questions_count=payload.questions_count,
    )

    course = Course(
        title=content["title"],
        topic=payload.topic,
        audience=payload.audience,
        difficulty=payload.difficulty,
        language=payload.language,
        status="generated",
        raw_content_json=json.dumps(content, ensure_ascii=False),
    )

    db.add(course)
    db.commit()
    db.refresh(course)

    return course, content


def get_course(db: Session, course_id: int):
    return db.query(Course).filter(Course.id == course_id).first()


def get_course_content(db: Session, course_id: int):
    course = get_course(db, course_id)
    if not course:
        return None
    return json.loads(course.raw_content_json)