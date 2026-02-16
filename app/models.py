from sqlalchemy import Column, String, Text, Boolean, Integer, ForeignKey, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.db import Base


class Article(Base):
    __tablename__ = "articles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    url = Column(Text, unique=True, nullable=False)
    title = Column(Text)
    summary = Column(Text)
    raw_html = Column(Text)
    content_hash = Column(Text)
    status = Column(String(20))
    llm_model = Column(String(50))
    created_at = Column(TIMESTAMP, server_default=func.now())


class ArticleSection(Base):
    __tablename__ = "article_sections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id", ondelete="CASCADE"))
    section_title = Column(Text)
    section_order = Column(Integer)
    section_text = Column(Text)


class Entity(Base):
    __tablename__ = "entities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id", ondelete="CASCADE"))
    entity_name = Column(Text)
    entity_type = Column(String(20))


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id", ondelete="CASCADE"))
    question_text = Column(Text)
    difficulty = Column(String(10))
    explanation = Column(Text)
    source_section = Column(Text)
    created_at = Column(TIMESTAMP, server_default=func.now())


class QuizOption(Base):
    __tablename__ = "quiz_options"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    question_id = Column(UUID(as_uuid=True), ForeignKey("quiz_questions.id", ondelete="CASCADE"))
    option_text = Column(Text)
    is_correct = Column(Boolean, default=False)
    option_order = Column(Integer)


class RelatedTopic(Base):
    __tablename__ = "related_topics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    article_id = Column(UUID(as_uuid=True), ForeignKey("articles.id", ondelete="CASCADE"))
    topic = Column(Text)