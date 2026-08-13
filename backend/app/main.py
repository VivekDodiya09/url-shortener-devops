from fastapi import FastAPI

app = FastAPI(
    title="URL Shortener API",
    description="A cloud-native URL shortening service",
    version="1.0.0"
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