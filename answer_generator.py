
import json
from pathlib import Path

import faiss
import numpy as np
import torch

from sentence_transformers import SentenceTransformer
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

VECTOR_DIR = PROJECT_DIR / "vector_store"

INDEX_PATH = VECTOR_DIR / "index.faiss"
METADATA_PATH = VECTOR_DIR / "chunks.json"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GENERATION_MODEL = "google/flan-t5-base"

# Initial retrieval threshold; will be evaluated with tests
SIMILARITY_THRESHOLD = 0.40

NO_ANSWER = (
    "I could not find this information in the available documents."
)


# ==================================================
# 2. LOAD DOCUMENT SEARCH SYSTEM
# ==================================================

print("\nLoading document search system...")

if not INDEX_PATH.exists():
    raise FileNotFoundError(
        "FAISS index not found. Run embeddings.py first."
    )

if not METADATA_PATH.exists():
    raise FileNotFoundError(
        "Document metadata not found. Run embeddings.py first."
    )

embedding_model = SentenceTransformer(EMBEDDING_MODEL)

index = faiss.read_index(str(INDEX_PATH))

with open(METADATA_PATH, "r", encoding="utf-8") as file:
    chunks = json.load(file)

if not chunks or index.ntotal == 0:
    raise ValueError("The document database is empty.")

if index.ntotal != len(chunks):
    raise ValueError(
        "FAISS index and document metadata do not match. "
        "Run embeddings.py again."
    )


# ==================================================
# 3. LOAD HUGGING FACE LANGUAGE MODEL
# ==================================================

print("\nLoading FLAN-T5 language model...")

tokenizer = AutoTokenizer.from_pretrained(GENERATION_MODEL)

model = AutoModelForSeq2SeqLM.from_pretrained(
    GENERATION_MODEL
)

model.eval()

print("\nINDUSTRIAL CHATBOT IS READY!")


# ==================================================
# 4. RETRIEVE RELEVANT DOCUMENTS
# ==================================================

def retrieve_documents(question, top_k=3):
    """
    Search the FAISS database for relevant document chunks.
    """

    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    question_embedding = np.asarray(
        question_embedding,
        dtype="float32"
    )

    number_of_results = min(top_k, len(chunks))

    scores, indices = index.search(
        question_embedding,
        number_of_results
    )

    results = []

    for score, chunk_index in zip(scores[0], indices[0]):

        if chunk_index < 0:
            continue

        results.append({
            "score": float(score),
            "data": chunks[int(chunk_index)]
        })

    return results


# ==================================================
# 5. GENERATE DOCUMENT-BASED ANSWERS
# ==================================================

def generate_answer(question):
    """
    Generate answers using retrieved industrial documents.
    """

    results = retrieve_documents(question)

    # Check whether documents were retrieved
    if not results:
        return NO_ANSWER, []

    # Find the best similarity score
    best_score = results[0]["score"]

    print(
        "\nBest document similarity:",
        round(best_score, 3)
    )

    # Reject questions with weak similarity
    if best_score < SIMILARITY_THRESHOLD:
        return NO_ANSWER, []

    # Prepare document context
    context_parts = []

    for result in results:

        document = result["data"]

        context_parts.append(
            f"Source: {document['source']}\n"
            f"Information: {document['text']}"
        )

    context = "\n\n".join(context_parts)

    # Construct the prompt
    prompt = f"""
You are an industrial document assistant.

Use only the information explicitly available
in the following context.

Do not use outside knowledge.

If the answer is not present in the context,
reply exactly:
{NO_ANSWER}

Context:
{context}

Question:
{question}

Answer:
"""

    # Convert prompt into model inputs
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        max_length=512,
        truncation=True
    )

    # Generate response
    with torch.inference_mode():

        outputs = model.generate(
            **inputs,
            max_new_tokens=120,
            num_beams=4,
            early_stopping=True
        )

    answer = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    ).strip()

    # Collect unique source filenames
    sources = sorted(set(
        result["data"]["source"]
        for result in results
    ))

    # Return answer and sources
    return answer, sources


# ==================================================
# 6. TERMINAL CHATBOT INTERFACE
# ==================================================

if __name__ == "__main__":

    print("\n" + "=" * 50)
    print("       AI-POWERED INDUSTRIAL CHATBOT")
    print("=" * 50)

    print("\nAsk questions about your industrial documents.")
    print("Type 'exit' to close the chatbot.")

    while True:

        question = input(
            "\nAsk an industrial question: "
        ).strip()

        if question.lower() == "exit":
            print("\nThank you for using the Industrial Chatbot!")
            break

        if not question:
            print("\nPlease enter a valid question.")
            continue

        try:

            answer, sources = generate_answer(question)

            print("\nCHATBOT ANSWER:")
            print(answer)

            print("\nDOCUMENT SOURCES:")

            if sources:
                for source in sources:
                    print("-", source)
            else:
                print("No relevant document source found.")

        except Exception as error:

            print("\nAn error occurred:")
            print(error)
