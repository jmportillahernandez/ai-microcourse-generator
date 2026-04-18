import json
from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def generate_course_content(
    topic: str,
    audience: str,
    difficulty: str,
    language: str,
    lessons_count: int,
    questions_count: int,
) -> dict:
    prompt = f"""
You are an expert instructional designer and e-learning content creator.

Generate a microcourse in JSON format only.
The course must be concise, practical, and professional.

Requirements:
- Topic: {topic}
- Audience: {audience}
- Difficulty: {difficulty}
- Language: {language}
- Number of lessons: {lessons_count}
- Number of quiz questions: {questions_count}

Return valid JSON with this exact structure:

{{
  "title": "course title",
  "description": "short description",
  "learning_objectives": ["objective 1", "objective 2", "objective 3"],
  "lessons": [
    {{
      "title": "lesson title",
      "content": "lesson content in html-friendly paragraphs"
    }}
  ],
  "quiz": [
    {{
      "question": "question text",
      "options": ["option A", "option B", "option C", "option D"],
      "correct_answer": "option A"
    }}
  ]
}}

Do not include markdown fences. Only return raw JSON.
"""

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        input=prompt,
    )

    text = response.output_text.strip()
    return json.loads(text)