from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "FastAPI is running!"}

from app.health import router as health_router
from app.routes.user import router as user_router

app.include_router(health_router)
app.include_router(user_router)