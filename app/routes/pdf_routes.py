
import os
import time
from fastapi import APIRouter, UploadFile, File
from app.utils.pdf_utils import extract_text, chunk_text
from app.services.embeddings_services import get_embedding
from app.services.vector_store import store_chunks, search_chunks
from app.services.qa_services import generate_answer


UPLOAD_DIR = "app/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

router = APIRouter(
    prefix="/pdf",
    tags=["PDF"]
)


@router.get("/")
def home():
    return {"message": "AI PDF Q&A Agent Running"}

@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    text = extract_text(file_path)

    chunks = chunk_text(text)

    embeddings = []

    for chunk in chunks:
        embedding = get_embedding(chunk)
        embeddings.append(embedding)

    store_chunks(chunks, embeddings)

    return {
        "message": "PDF processed successfully",
        "chunks": len(chunks)
    }

@router.post("/ask")
def ask_question(question: str):
    start_time = time.time()

    query_embedding = get_embedding(question)

    retrieved_chunks = search_chunks(query_embedding)

    context = "\n".join(retrieved_chunks)

    answer = generate_answer(context, question)

    latency = round(time.time() - start_time, 2)

    return {
        "question": question,
        "answer": answer,
        "latency_seconds": latency,
        "retrieved_chunks": retrieved_chunks
    }
