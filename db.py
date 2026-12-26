import chromadb
from embed import get_embedding
from loader import get_pdf_pages


client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    name='rulebook',
    configuration={"hnsw":{"space":"cosine"}}
)


def chunk_text(text, size=500, overlap=100):
    chunks = []
    start  = 0 
    while start < len(text):
        chunks.append(text[start:start+size])
        start = start + size - overlap
    return chunks


pdf_pages = get_pdf_pages()

chunks = {}
for chunk in pdf_pages:
    chunks[chunk['page']] = chunk_text(chunk['text'])

ids = []
documents = []
metadatas = []

for page,page_chunk in chunks.items():
    for i,text in enumerate(page_chunk):
        ids.append(f"p{page}-c{i}")
        documents.append(text)
        metadatas.append({"page":page})


collection.upsert(
    ids=ids,
    documents=documents,
    metadatas=metadatas,
    embeddings=[get_embedding(d) for d in documents]
)

