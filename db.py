import chromadb
from embed import get_embedding

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    name='rulebook',
    configuration={"hnsw":{"space":"cosine"}}
)

chunks = [
    "Fee payment has to be done online",
    "The re-appear exam form must be filled by 15 March",
    "Hostel rooms are allotted in July",
    "Admission requires the original marksheet",
]
collection.upsert(
    ids=[f"c{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=[get_embedding(c) for c in chunks]
)

print("Total chunks: ",collection.count())