
from database.vector_store import MiniVectorDB

db = MiniVectorDB()

# Insert documents
db.insert_text(
    1,
    "I love machine learning",
    {"category": "AI"}
)

db.insert_text(
    2,
    "Artificial intelligence is fascinating",
    {"category": "AI"}
)

db.insert_text(
    3,
    "I enjoy playing cricket",
    {"category": "Sports"}
)

# Save database
db.save()

# Search using natural language
results = db.search_text(
    "I am interested in artificial intelligence",
    top_k=2
)

for result in results:
    print(result)