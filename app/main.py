from fastapi import FastAPI

from app.routers import health

app = FastAPI(title="Astro Hub API")
app.include_router(health.router, prefix="/api")

