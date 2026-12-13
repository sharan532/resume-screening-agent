from pathlib import Path

from ingest.chunking import split_into_chunks
from ingest.store import embed_documents, get_collection

DATA = Path("data")
SOURCES = {"job_description": DATA / "job_descriptions", "resume": DATA / "resumes"}


def main():
    collection = get_collection(reset=True)  # reset so re-running never duplicates
    total = 0
    for doc_type, folder in SOURCES.items():
        for path in sorted(folder.glob("*.txt")):
            chunks = split_into_chunks(path.read_text(encoding="utf-8"))
            collection.add(
                ids=[f"{path.stem}-{i}" for i in range(len(chunks))],
                documents=chunks,
                embeddings=embed_documents(chunks),
                metadatas=[
                    {"doc_type": doc_type, "source": path.stem, "chunk_index": i}
                    for i in range(len(chunks))
                ],
            )
            print(f"{doc_type:16} {path.name:28} {len(chunks)} chunks")
            total += len(chunks)
    print(f"\nTotal chunks stored: {total}")


if __name__ == "__main__":
    main()