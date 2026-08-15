from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session
import secrets
import string

from .database import Base, SessionLocal, engine
from .models import URL


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="URL Shortener API",
    description="A containerised URL shortening service",
    version="1.0.0"
)


class URLRequest(BaseModel):
    url: str


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits

    return "".join(
        secrets.choice(characters)
        for _ in range(length)
    )


@app.get("/")
def root():
    return {
        "message": "URL Shortener API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/shorten")
def shorten_url(
    request: URLRequest,
    db: Session = Depends(get_db)
):
    short_code = generate_short_code()

    new_url = URL(
        original_url=str(request.url),
        short_code=short_code
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    return {
        "original_url": new_url.original_url,
        "short_code": new_url.short_code
    }


@app.get("/{short_code}")
def redirect_to_url(
    short_code: str,
    db: Session = Depends(get_db)
):
    url = (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )

    if not url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    return RedirectResponse(url.original_url)