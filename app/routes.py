from fastapi import APIRouter, UploadFile, File, HTTPException
import os 
from app.schemas import QuestionRequest
from app.document_loader import load_pdf, load_txt
from app.embedding_service import create_embedding
from app.vector_store import add_embeddings
from app.rag_service import generate_answer, chunk_text

router = APIRouter()

UPLOAD_DIR = "data"


@router.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code = 400,
            detail = "Unsupported file type. Please upload a PDF or TXT file.")
    
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path,"wb")as f:
        f.write(await file.read())

    if file.filename.endswith(".pdf"):
        text = load_pdf(file_path)

    else:
        text = load_txt(file_path)

    
    chunks = chunk_text(text)

    embeddings = create_embedding(chunks)

    add_embeddings(chunks, embeddings)

    return {
        "message":"Document uploaded and processed successfully",
        "total_chunks":len(chunks)
    }

@router.post("/ask-document")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException (
            status_code = 400,
            detail = "Question cannot be empty"
        )
    
    answer = generate_answer (request.question)

    return {"answer": answer}