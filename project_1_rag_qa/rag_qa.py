from dotenv import load_dotenv
from openai import OpenAI
from vector_store import build_vector_store

load_dotenv()
client = OpenAI()


def retrieve_context(collection, question, top_k=3):
    results = collection.query(query_texts=[question], n_results=top_k)
    docs = results["documents"][0]
    metas = results["metadatas"][0]

    context_blocks = []
    sources = []

    for doc, meta in zip(docs, metas):
        label = f"{meta['source']}, Chunk {meta['chunk_id']}"
        context_blocks.append(f"[{label}]\n{doc}")
        sources.append(label)

    return "\n\n---\n\n".join(context_blocks), sources


def ask_rag(collection, question, top_k=3):
    context, sources = retrieve_context(collection, question, top_k=top_k)

    system_prompt = (
        "You are a technical assistant for plant operations and safety manuals. "
        "Answer the user's question using ONLY the provided context. "
        "Cite the exact source and chunk number in brackets, like [acid_safety.txt, Chunk 0]. "
        "If the answer is not in the provided context, say: "
        "'I don't know based on the provided documents.'"
    )

    user_prompt = f"Context:\n{context}\n\nQuestion: {question}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    answer = response.choices[0].message.content
    tokens = response.usage.total_tokens if response.usage else 0

    print(f"\nAnswer:\n{answer}")
    print(f"\nRetrieved Sources: {', '.join(sources)}")
    print(f"Tokens Used: {tokens}\n")
    return answer, sources, tokens


if __name__ == "__main__":
    collection = build_vector_store()
    print("Plant Manual Q&A Ready! Type 'quit' to exit.\n")

    while True:
        question = input("Ask a question: ").strip()
        if question.lower() in ("quit", "exit"):
            break
        if not question:
            continue
        ask_rag(collection, question)