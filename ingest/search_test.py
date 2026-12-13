import sys

from ingest.store import embed_query, get_collection

query = " ".join(sys.argv[1:]) or "Python experience"
collection = get_collection()

results = collection.query(
    query_embeddings=[embed_query(query)],
    n_results=4,
    where={"doc_type": "resume"},
)

print(f"Query: {query}\n")
for doc, meta, dist in zip(
    results["documents"][0], results["metadatas"][0], results["distances"][0]
):
    print(f"[{meta['source']}] distance={dist:.3f}")
    print(doc, "\n")