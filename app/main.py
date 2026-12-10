from fastapi import FastAPI

app = FastAPI(
    title="Cloud Inventory Management Platform",
    description="Inventory management API for video games",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Cloud Inventory Management Platform"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
