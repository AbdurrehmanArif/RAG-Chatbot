from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title = "RAG CHATBOT API",
    description = "This API is designed to provide a chatbot interface that utilizes Retrieval-Augmented Generation (RAG) techniques. The chatbot can retrieve relevant information from a knowledge base and Generate Responses based on that information.",
    version = "1.0.0"
)

app.include_router(router)