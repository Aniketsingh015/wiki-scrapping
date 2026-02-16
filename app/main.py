from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.quiz_routes import router as quiz_router

app = FastAPI(title="Wiki Quiz Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(quiz_router, prefix="/api")