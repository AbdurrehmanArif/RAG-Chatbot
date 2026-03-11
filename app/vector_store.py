import chromadb
client = chromadb.Client()

collection = client.get_or_create_collection(name = "documents")


def add_embeddings(text_chunks, embeddings):
    ids = [f"doc_{i}"for i in range(len(text_chunks))]

    collection.add(
        documents = text_chunks,
        embeddings = embeddings,
        ids = ids
    )

def search_similar(query_embedding, k=3):
    results = collection.query(
        query_embeddings = [query_embedding],
        n_results = k
    )
    return results["documents"][0]