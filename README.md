# AI PDF Q&A Agent

A production-style AI application that allows users to upload PDFs and ask questions using Retrieval-Augmented Generation (RAG).

## Features

- PDF upload
- Text extraction
- Semantic search
- AI-powered Q&A
- ChromaDB vector storage
- Dockerized deployment
- FastAPI backend

## Tech Stack

- Python
- FastAPI
- OpenAI API
- ChromaDB
- Docker

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload