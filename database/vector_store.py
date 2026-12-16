
from database.similarity import cosine_similarity
from database.storage import save_data, load_data
from embeddings.embedder import Embedder


class MiniVectorDB:

    def __init__(self):
        self.embedder = Embedder()
        self.store = {}

    # Insert a document and its vector
    def insert(self, id, text, vector, metadata=None):

        self.store[id] = {
            "text": text,
            "vector": vector,
            "metadata": metadata or {}
        }

    # Retrieve a document using its ID
    def get(self, id):

        return self.store.get(id)

    # Delete a document using its ID
    def delete(self, id):

        if id in self.store:
            del self.store[id]
            return True

        return False

    # Search for similar vectors
    def search(self, query_vector, top_k=3):

        results = []

        for id, document in self.store.items():

            score = cosine_similarity(
                query_vector,
                document["vector"]
            )

            results.append({
                "id": id,
                "text": document["text"],
                "score": score,
                "metadata": document["metadata"]
            })

        # Sort by similarity score (highest first)
        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        # Return top K results
        return results[:top_k]
    
    def save(self):

        data = [
            {"id": id, **document}
            for id, document in self.store.items()
       ]

        save_data(data)


    def load(self):

        data = load_data()

        self.store = {
            item["id"]: {
                "text": item["text"],
                "vector": item["vector"],
                "metadata": item["metadata"]
            }
            for item in data
      }

    
    def insert_text(self, id, text, metadata=None):

        embedder = Embedder()

        vector = embedder.generate_embedding(text)

        self.insert(id, text, vector, metadata)

    def search_text(self, query, top_k=3):

        query_vector = self.embedder.generate_embedding(query)

        return self.search(query_vector, top_k)