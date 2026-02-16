from pydantic import BaseModel, HttpUrl


class QuizRequest(BaseModel):
    url: HttpUrl