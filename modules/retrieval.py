from modules.vector_store import get_collection, embed

def retrieve(question, project, top_k=4):
    collection = get_collection(project)
    if collection.count() == 0:
        return []
    query_vector = embed([question])[0]
    result = collection.query(
        query_embeddings=[query_vector],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )
    passages = []
    for doc, meta, distance in zip(
        result["documents"][0], result["metadatas"][0], result["distances"][0]
    ):
        passages.append({
            "text": doc,
            "source": meta.get("source", "unknown"),
            "page": meta.get("page") or "N/A",
            "distance": float(distance)
        })
    return passages
