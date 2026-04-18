def build_course_html(course: dict) -> str:
    objectives_html = "".join(
        f"<li>{objective}</li>" for objective in course.get("learning_objectives", [])
    )

    lessons_html = ""
    for index, lesson in enumerate(course.get("lessons", []), start=1):
        lessons_html += f"""
        <section class="lesson">
            <h2>Lección {index}: {lesson['title']}</h2>
            <div>{lesson['content']}</div>
        </section>
        """

    quiz_html = ""
    for index, question in enumerate(course.get("quiz", []), start=1):
        options_html = "".join(
            f"<li>{option}</li>" for option in question["options"]
        )
        quiz_html += f"""
        <section class="quiz-question">
            <h3>Pregunta {index}</h3>
            <p><strong>{question['question']}</strong></p>
            <ul>{options_html}</ul>
            <p><em>Respuesta correcta: {question['correct_answer']}</em></p>
        </section>
        """

    return f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{course['title']}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 900px;
            margin: 40px auto;
            line-height: 1.6;
            color: #222;
            padding: 0 20px;
        }}
        h1, h2, h3 {{
            color: #1f2937;
        }}
        .lesson, .quiz-question {{
            margin-bottom: 30px;
            padding: 20px;
            border: 1px solid #ddd;
            border-radius: 10px;
        }}
        .description {{
            margin-bottom: 20px;
        }}
    </style>
</head>
<body>
    <h1>{course['title']}</h1>
    <p class="description">{course['description']}</p>

    <h2>Objetivos de aprendizaje</h2>
    <ul>{objectives_html}</ul>

    <h2>Contenido del curso</h2>
    {lessons_html}

    <h2>Evaluación</h2>
    {quiz_html}
</body>
</html>
"""