from app.services.wiki_scraper import scrape_wikipedia
from app.services.llm_service import generate_quiz
from app.repositories.quiz_repository import save_article, get_all_articles


def process_quiz(db, url: str):
    """
    Main pipeline:
    URL -> Scrape Wikipedia -> Generate Quiz -> Save to DB
    """

    url = str(url)


    scraped = scrape_wikipedia(url)

    combined_text = scraped["summary"] + " ".join(
        s["content"] for s in scraped["sections"]
    )

    
    quiz_json = generate_quiz(combined_text)

    print("Generated Quiz JSON:", quiz_json[:200])

    
    article_id = save_article(db, url, scraped, quiz_json)

    return {"article_id": str(article_id)}


def fetch_history(db):
    """
    Fetch all previously generated quizzes.
    """

    articles = get_all_articles(db)

    return [
        {
            "id": str(a.id),
            "title": a.title,
            "url": a.url,
            "created_at": a.created_at
        }
        for a in articles
    ]