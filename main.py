# pyrefly: ignore [missing-import]
from fastapi import FastAPI
from src.routes.productRoute import productRoutes


app = FastAPI(title="FastAPI+Lagchain project",
description="to clear all the fastapi fundamentals and integrating it with langchain framework also building an agentic project at the end")

@app.get("/home")
def home():
    return {
        "message":"server is running successfully"
    }

app.include_router(productRoutes, prefix="/products")