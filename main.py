from fastapi import FastAPI

from app.config import settings
from app.database import Base, engine
from app.routes.products import router as products_router

Base.metadata.create_all(bind=engine)  # Use Alembic migrations for production.

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(products_router, prefix=settings.api_v1_prefix)


@app.get("/health", tags=["operations"])
def health():
    return {"status": "ok", "service": "smartstock-api"}
