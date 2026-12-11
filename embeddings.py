
import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from document_loader import process_documents


# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
VECTOR_DIR = PROJECT_DIR / "vector_store"

INDEX_PATH = VECTOR_DIR / "index.faiss"
METADATA_PATH = VECTOR_DIR / "chunks.json"

# Hugging Face embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def build_vector_database():
    print("\nLOADING INDUSTRIAL DOCUMENTS")
    print("----------------------------")

    chunks = process_documents()

    if not chunks:
        print("No document chunks found. Check your documents folder.")
        return

    print("Total chunks:", len(chunks))

    print("\nLoading embedding model...")
    print("The first download may take some time.")

    model = SentenceTransformer(EMBEDDING_MODEL)

    texts = [item["text"] for item in chunks]

    print("\nConverting text into embeddings...")

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    # Create FAISS similarity-search index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    # Create vector storage folder
    VECTOR_DIR.mkdir(parents=True, exist_ok=True)

    # Save FAISS index
    faiss.write_index(index, str(INDEX_PATH))

    # Save text and source information
    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print("\nVECTOR DATABASE CREATED SUCCESSFULLY!")
    print("Embedding dimensions:", dimension)
    print("Vectors stored:", index.ntotal)
    print("Index saved at:", INDEX_PATH)
    print("Metadata saved at:", METADATA_PATH)


def test_search(question):
    print("\nTESTING DOCUMENT SEARCH")
    print("-----------------------")
    print("Question:", question)

    model = SentenceTransformer(EMBEDDING_MODEL)

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    number_of_results = min(3, len(chunks))

    scores, indices = index.search(
        query_embedding,
        number_of_results
    )

    for rank, (score, chunk_index) in enumerate(
        zip(scores[0], indices[0]), start=1
    ):
        if chunk_index < 0:
            continue

        result = chunks[int(chunk_index)]

        print(f"\nResult {rank}")
        print("Source:", result["source"])
        print("Similarity score:", round(float(score), 3))
        print("Content:", result["text"])


if __name__ == "__main__":
    build_vector_database()

    if INDEX_PATH.exists() and METADATA_PATH.exists():
        test_search("What are the common causes of motor overheating?")


