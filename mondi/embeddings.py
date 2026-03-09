# Long-Term Memory (Vector Database)

import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.Client()

collection = client.get_or_create_collection("mondi_memory")

def store_memory(text):

    emb = model.encode(text).tolist()

    collection.add(
        documents=[text],
        embeddings=[emb],
        ids=[str(hash(text))]
    )

def search_memory(query):

    emb = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[emb],
        n_results=3
    )

    return results["documents"]
