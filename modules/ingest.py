import hashlib
from modules.text_extract import extract_file
from modules.chunking import chunk_text
from modules.vector_store import get_collection, embed

def ingest_files(uploaded_files, project):
    collection = get_collection(project)
    all_ids, all_docs, all_meta = [], [], []
    file_count = 0

    for uploaded in uploaded_files:
        pages = extract_file(uploaded)
        file_count += 1
        for page_item in pages:
            pieces = chunk_text(page_item["text"])
            for chunk_no, piece in enumerate(pieces):
                digest = hashlib.sha256(
                    f"{uploaded.name}|{page_item.get('page')}|{chunk_no}|{piece}".encode("utf-8")
                ).hexdigest()
                all_ids.append(digest)
                all_docs.append(piece)
                all_meta.append({
                    "source": uploaded.name,
                    "page": page_item.get("page") or 0,
                    "chunk": chunk_no,
                    "project": project
                })

    if not all_docs:
        raise ValueError("No extractable text found. The PDF may be scanned or image-only.")
    vectors = embed(all_docs)
    collection.upsert(ids=all_ids, documents=all_docs, metadatas=all_meta, embeddings=vectors)
    return {"files": file_count, "chunks": len(all_docs)}
