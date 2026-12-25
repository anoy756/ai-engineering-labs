import chromadb
from chunker import load_and_chunk_docs


def build_vector_store():
    # 1. Connect to a local ChromaDB folder (saves to disk so you don't lose it)
    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_or_create_collection(name="plant_manuals")

    # 2. Load the 9 chunks from your chunker.py
    chunks = load_and_chunk_docs("docs")

    # 3. Prepare the 3 lists ChromaDB expects
    ids = []
    documents = []
    metadatas = []

    for item in chunks:
        unique_id = f"{item['source']}_chunk_{item['chunk_id']}"
        ids.append(unique_id)
        documents.append(item["text"])
        metadatas.append({
            "source": item["source"],
            "chunk_id": item["chunk_id"],
        })

    # 4. Convert chunks to embeddings and save them in ChromaDB
    collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
    print(f"Saved {len(ids)} chunks into ChromaDB!\n")
    return collection


def search_docs(collection, question, top_k=2):
    results = collection.query(query_texts=[question], n_results=top_k)

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    for doc, meta in zip(docs, metas):
        print(f"--- Match from {meta['source']} (Chunk {meta['chunk_id']}) ---")
        print(doc)
        print()


if __name__ == "__main__":
    collection = build_vector_store()

    test_question = "What gloves do I need for sulfuric acid?"
    print(f"Question: {test_question}\n")
    search_docs(collection, test_question, top_k=2)