# AI Microcourse Generator

Generador inteligente de microcursos con IA capaz de crear contenido educativo, evaluaciones automáticas y paquetes SCORM básicos.

## Funcionalidades
- Generación automática de microcursos
- Creación de objetivos de aprendizaje
- Generación de lecciones
- Creación automática de quiz
- Exportación de contenido HTML
- Empaquetado SCORM básico

## Stack
- Python
- FastAPI
- MySQL
- SQLAlchemy
- OpenAI API

## Ejecutar
```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload


SQL

CREATE DATABASE ai_microcourses CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE ai_microcourses;

CREATE TABLE courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    topic VARCHAR(255) NOT NULL,
    audience VARCHAR(255) NULL,
    difficulty VARCHAR(100) NULL,
    language VARCHAR(50) NOT NULL DEFAULT 'es',
    status VARCHAR(50) NOT NULL DEFAULT 'generated',
    raw_content_json LONGTEXT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


EJEMPLO DE USO

Generar curso

curl -X POST "http://127.0.0.1:8000/courses/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Fundamentos de ventas consultivas",
    "audience": "asesores comerciales junior",
    "difficulty": "intermedio",
    "language": "es",
    "lessons_count": 3,
    "questions_count": 5
  }'

Ver contenido del curso

curl "http://127.0.0.1:8000/courses/1/content"

Exportar SCORM

curl -X POST "http://127.0.0.1:8000/exports/1/scorm"