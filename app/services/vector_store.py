import chromadb

client = chromadb.PersistentClient(path="./app/chroma_db")

collection = client.get_or_create_collection(
    name="pdf_documents"
)


def store_chunks(chunks, embeddings):
    ids = [str(i) for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )


def search_chunks(query_embedding, top_k=3):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results["documents"][0]
