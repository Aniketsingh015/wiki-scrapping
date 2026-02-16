from sqlalchemy.orm import Session
from app.models import Article, QuizQuestion, QuizOption, RelatedTopic, ArticleSection
import json


def save_article(db: Session, url: str, scraped: dict, quiz_json: str):
    """
    Saves scraped article + generated quiz into database.
    If article already exists (same URL), reuse it instead of inserting again.
    """

    
    existing_article = db.query(Article).filter(Article.url == url).first()

    if existing_article:
        return existing_article.id 


   
    article = Article(
        url=url,
        title=scraped["title"],
        summary=scraped["summary"],
        raw_html=scraped["raw_html"],
        status="processed",
        llm_model="simulated" 
    )

    db.add(article)
    db.flush()  


   
    for index, sec in enumerate(scraped["sections"]):
        section = ArticleSection(
            article_id=article.id,
            section_title=sec["title"],
            section_order=index,
            section_text=sec["content"]
        )
        db.add(section)


   
    quiz_data = json.loads(quiz_json)


    
    for q in quiz_data["quiz"]:

        question = QuizQuestion(
            article_id=article.id,
            question_text=q["question"],
            difficulty=q["difficulty"],
            explanation=q["explanation"]
        )

        db.add(question)
        db.flush()  


        for idx, option in enumerate(q["options"]):
            opt = QuizOption(
                question_id=question.id,
                option_text=option,
                is_correct=(option == q["answer"]),
                option_order=idx
            )
            db.add(opt)


    # STEP 6 — Save Related Topics
    for topic in quiz_data.get("related_topics", []):
        db.add(RelatedTopic(article_id=article.id, topic=topic))


    # STEP 7 — Commit everything
    db.commit()

    return article.id



def get_all_articles(db: Session):
    """
    Returns history list for frontend History section.
    """
    return db.query(Article).order_by(Article.created_at.desc()).all()



def get_quiz_by_article(db: Session, article_id: str):
    """
    Fetch full quiz for a given article.
    Used when user clicks 'View Quiz'.
    """

    questions = db.query(QuizQuestion).filter(
        QuizQuestion.article_id == article_id
    ).all()

    result = []

    for q in questions:
        options = db.query(QuizOption).filter(
            QuizOption.question_id == q.id
        ).order_by(QuizOption.option_order).all()

        result.append({
            "question": q.question_text,
            "difficulty": q.difficulty,
            "explanation": q.explanation,
            "options": [o.option_text for o in options],
            "answer": next(o.option_text for o in options if o.is_correct)
        })

    return result