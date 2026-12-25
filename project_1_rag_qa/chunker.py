import os

from pypdf import PdfReader


def chunk_text(text, chunk_size=400, overlap=50):
    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        chunk = text[start : start + chunk_size].strip()
        if chunk:
            chunks.append(chunk)

    return chunks


def read_file(file_path):
    if file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    if file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        pages_text = []
        for page in reader.pages:
            pages_text.append(page.extract_text() or "")
        return "\n".join(pages_text)

    return ""


def load_and_chunk_docs(folder_path="docs"):
    all_chunks = []

    for filename in sorted(os.listdir(folder_path)):
        if not filename.endswith((".txt", ".pdf")):
            continue

        file_path = os.path.join(folder_path, filename)
        text = read_file(file_path)
        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "source": filename,
                "chunk_id": i,
                "text": chunk,
            })

    return all_chunks


if __name__ == "__main__":
    results = load_and_chunk_docs("docs")
    print(f"Total chunks created: {len(results)}\n")

    for item in results[:2]:
        print(f"--- {item['source']} (Chunk {item['chunk_id']}) ---")
        print(item["text"])
        print()