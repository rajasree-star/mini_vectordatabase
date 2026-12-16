
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from database.vector_store import MiniVectorDB

app = FastAPI(title="Mini Vector Database API")

# Create one database instance
db = MiniVectorDB()

# Load previously saved documents
db.load()

# Request structure for inserting documents
class Document(BaseModel):
    id: int
    text: str
    metadata: dict = Field(default_factory=dict)

# Request structure for searching
class SearchQuery(BaseModel):
    query: str
    top_k: int = Field(default=3, ge=1)

# Insert document
@app.post("/insert")
def insert_document(document: Document):

    if db.get(document.id) is not None:
        raise HTTPException(
            status_code=409,
            detail="Document ID already exists"
        )

    db.insert_text(
        document.id,
        document.text,
        document.metadata
    )

    db.save()

    return {
        "message": "Document inserted successfully",
        "id": document.id
    }

# Search similar documents
@app.post("/search")
def search_documents(request: SearchQuery):

    results = db.search_text(
        request.query,
        request.top_k
    )

    return {
        "query": request.query,
        "results": results
    }

# Retrieve all documents
@app.get("/documents")
def get_documents():

    return [
        {
            "id": id,
            "text": document["text"],
            "metadata": document["metadata"]
        }
        for id, document in db.store.items()
    ]

# Delete a document
@app.delete("/delete/{document_id}")
def delete_document(document_id: int):

    deleted = db.delete(document_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    db.save()

    return {
        "message": "Document deleted successfully",
        "id": document_id
    }