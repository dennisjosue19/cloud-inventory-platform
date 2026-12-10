from fastapi import FastAPI

from app.api.routes.health import router as health_router

app = FastAPI(
    title="Cloud Inventory Management Platform",
    description="Inventory management API for video games",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Cloud Inventory Management Platform"}

app.include_router(health_router)

