from fastapi import FastAPI
from app.config import settings
from app.database import Base, engine
from app.routers.courses import router as courses_router
from app.routers.exports import router as exports_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME)

app.include_router(courses_router)
app.include_router(exports_router)


@app.get("/")
def root():
    return {
        "app": settings.APP_NAME,
        "status": "ok",
        "message": "AI Microcourse Generator running successfully"
    }