from pydantic import BaseModel, Field


class CourseGenerateRequest(BaseModel):
    topic: str = Field(..., min_length=3, max_length=255)
    audience: str = Field(..., min_length=3, max_length=255)
    difficulty: str = Field(default="intermedio", min_length=3, max_length=100)
    language: str = Field(default="es", pattern="^(es|en)$")
    lessons_count: int = Field(default=3, ge=1, le=10)
    questions_count: int = Field(default=5, ge=3, le=10)


class CourseResponse(BaseModel):
    id: int
    title: str
    topic: str
    audience: str | None = None
    difficulty: str | None = None
    language: str
    status: str

    class Config:
        from_attributes = True


class CourseContentResponse(BaseModel):
    id: int
    title: str
    content: dict


class ExportResponse(BaseModel):
    message: str
    file_path: str