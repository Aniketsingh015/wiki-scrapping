from pydantic import BaseModel
from typing import List


class Option(BaseModel):
    option_text: str
    is_correct: bool


class Question(BaseModel):
    question_text: str
    difficulty: str
    explanation: str
    options: List[Option]


class QuizResponse(BaseModel):
    article_id: str