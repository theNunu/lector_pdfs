import chromadb
from chromadb.config import Settings
from historias import reforma_info, evangelizacion_info, brujas_info
from embedding_ollama.embedding_model import embeddings
# Initialize the Chroma client with persistent storage
client = chromadb.PersistentClient(path="db/")

# Create or get the collection
collection = client.get_or_create_collection(name="HistoriasCristianas")

# Add documents to the collection
collection.add(
    documents=[reforma_info, evangelizacion_info, brujas_info],
    metadatas=[
        {"source": "reforma protestante info"},
        {"source": "america evangelio info"},
        {"source": "brujas cazeria info"}
    ],
    ids=["id1", "id2", "id3"]
)

collection2 = client.get_or_create_collection(name="HistoriasCristianas2")

# Add documents to the collection
collection2.add(
    # embeddings=embeddings,
    documents=[reforma_info, evangelizacion_info, brujas_info],
    metadatas=[
        {"source": "reforma protestante info"},
        {"source": "america evangelio info"},
        {"source": "brujas cazeria info"}
    ],
    ids=["id1", "id2", "id3"]
)
