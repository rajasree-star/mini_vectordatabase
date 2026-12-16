# Mini Vector Database

A lightweight vector database built from scratch using Python, NumPy, and Sentence Transformers. It supports vector storage, semantic similarity search, Top-K retrieval, and JSON-based persistence, with a REST API powered by FastAPI.

## Overview

This project implements a simplified vector database that stores numerical embeddings and retrieves documents based on semantic similarity rather than exact keyword matching.

It uses a pretrained Sentence Transformer model to convert text into 384-dimensional embeddings and cosine similarity to identify relevant documents.

## Features

- **Vector Storage:** Store documents, embeddings, unique IDs, and metadata.
- **Embedding Generation:** Generate text embeddings using `all-MiniLM-L6-v2`.
- **Cosine Similarity:** Calculate similarity between vectors.
- **Semantic Search:** Retrieve documents based on meaning.
- **Top-K Retrieval:** Return the most similar documents.
- **JSON Persistence:** Save and load database records.
- **REST API:** Interact with the database through FastAPI.
- **CRUD Operations:** Insert, retrieve, search, and delete documents.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| NumPy | Vector calculations |
| Sentence Transformers | Embedding generation |
| FastAPI | REST API |
| Uvicorn | API server |
| JSON | Data persistence |

## Project Structure

```text
mini-vector-database/
│
├── database/
│   ├── __init__.py
│   ├── vector_store.py
│   ├── similarity.py
│   └── storage.py
│
├── embeddings/
│   ├── __init__.py
│   └── embedder.py
│
├── api/
│   ├── __init__.py
│   └── main.py
│
├── data/
│   └── vectors.json
│
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd mini-vector-database
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI server:

```bash
uvicorn api.main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/insert` | Insert a document |
| POST | `/search` | Perform semantic search |
| GET | `/documents` | Retrieve stored documents |
| DELETE | `/delete/{document_id}` | Delete a document |

### Example: Insert a document

```json
{
  "id": 1,
  "text": "Python is a programming language",
  "metadata": {
    "category": "Programming"
  }
}
```

### Example: Semantic search

```json
{
  "query": "I want to learn coding",
  "top_k": 3
}
```

## How It Works

1. A user submits text.
2. Sentence Transformers converts the text into an embedding.
3. The vector database stores the embedding and associated metadata.
4. A search query is converted into an embedding.
5. Cosine similarity compares the query against stored vectors.
6. The database returns the Top-K most similar documents.

## Current Limitations

- Uses brute-force similarity search.
- Stores data locally using JSON.
- Not optimized for large-scale datasets.
- Does not yet implement approximate nearest-neighbor indexing.

## Future Improvements

- Implement HNSW or IVF indexing.
- Add metadata filtering.
- Benchmark search performance.
- Explore batch insertion.
- Add a graphical user interface.
- Integrate the database into a Retrieval-Augmented Generation (RAG) application.

## Author

Developed as a hands-on project to understand vector databases, embeddings, semantic search, and backend development.