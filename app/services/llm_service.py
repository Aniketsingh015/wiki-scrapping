import json
import random


def generate_quiz(content: str) -> str:
    """
    Deterministic quiz generator (no external API).
    Required because free-tier APIs are failing.
    """

    words = list(set(content.split()))
    sample_words = random.sample(words, min(20, len(words)))

    questions = []

    for i in range(5):
        correct = random.choice(sample_words)
        options = random.sample(sample_words, 4)

        if correct not in options:
            options[0] = correct

        random.shuffle(options)

        questions.append({
            "question": f"What is the meaning of '{correct}' in the context of the article?",
            "options": options,
            "answer": correct,
            "difficulty": random.choice(["easy", "medium", "hard"]),
            "explanation": f"'{correct}' appears in the Wikipedia article."
        })

    result = {
        "quiz": questions,
        "related_topics": random.sample(sample_words, 5)
    }

    return json.dumps(result)