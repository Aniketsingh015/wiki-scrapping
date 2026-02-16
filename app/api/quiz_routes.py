from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Article, QuizQuestion, QuizOption
from app.schemas.request_schemas import QuizRequest
from app.services.quiz_service import process_quiz

router = APIRouter()

@router.post("/generate")
def generate_quiz(request: QuizRequest, db: Session = Depends(get_db)):
    return process_quiz(db, request.url)

@router.get("/history")
def get_history(db: Session = Depends(get_db)):
    articles = db.query(Article).order_by(Article.created_at.desc()).all()

    return [
        {
            "id": str(a.id),
            "title": a.title,
            "url": a.url,
            "created_at": a.created_at
        }
        for a in articles
    ]

@router.get("/quiz/{article_id}")
def get_quiz(article_id: str, db: Session = Depends(get_db)):

    questions = (
        db.query(QuizQuestion)
        .filter(QuizQuestion.article_id == article_id)
        .all()
    )

    if not questions:
        raise HTTPException(status_code=404, detail="Quiz not found")

    formatted_quiz = []

    for q in questions:
        options = (
            db.query(QuizOption)
            .filter(QuizOption.question_id == q.id)
            .order_by(QuizOption.option_order)
            .all()
        )

        formatted_quiz.append({
            "id": str(q.id),
            "question": q.question_text,  
            "difficulty": q.difficulty,
            "explanation": q.explanation,
            "options": [
                {
                    "text": opt.option_text,   
                    "is_correct": opt.is_correct
                }
                for opt in options
            ]
        })

    return formatted_quiz