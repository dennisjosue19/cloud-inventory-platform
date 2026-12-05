from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Cloud Inventory Management Platform"}
