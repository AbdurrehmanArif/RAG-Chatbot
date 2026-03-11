import os 
from dotenv import load_dotenv
import  google.generativeai as genai
from app.embedding_service import create_embedding
from app.vector_store import search_similar

load_dotenv()

genai.configure(api_key = os.getenv("GOOGLE_GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")


def chunk_text(text: str, chunk_size: int = 400, overlap:int = 50):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks



def generate_answer(question:str):
    """
    Generate answer to the question using: 
    1.Embedding similarity search 
    2. Google Gemini LLM
    """

    question_embedding = create_embedding([question])[0]

    chunks  = search_similar(question_embedding)

    context = "\n".join(chunks)


    prompt = f"""
Context:
{context}


Question:
{question}

Answer the question based ONLY on the context above.
"""
    

    response = model.generate_content(prompt)


    return response.text
