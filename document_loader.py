
import re
from pathlib import Path
from pypdf import PdfReader

# Locate the project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_DIR = PROJECT_DIR / "documents"


def load_documents():
    """Read TXT and PDF documents from the documents folder."""

    documents = []

    for file_path in DOCUMENT_DIR.iterdir():

        if file_path.suffix.lower() == ".txt":
            text = file_path.read_text(
                encoding="utf-8-sig",
                errors="replace"
            )

            if text.strip():
                documents.append({
                    "text": text,
                    "source": file_path.name
                })

        elif file_path.suffix.lower() == ".pdf":
            reader = PdfReader(str(file_path))

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""

                if text.strip():
                    documents.append({
                        "text": text,
                        "source": file_path.name,
                        "page": page_number
                    })

    return documents


def chunk_text(text, chunk_size=800, overlap=120):
    """Divide long text into smaller overlapping chunks."""

    text = re.sub(r"\s+", " ", text).strip()

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        # Avoid cutting a word where possible
        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start + int(chunk_size * 0.6):
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = max(end - overlap, start + 1)

    return chunks


def process_documents():
    """Load documents and convert them into chunks."""

    documents = load_documents()
    all_chunks = []

    for document in documents:

        chunks = chunk_text(document["text"])

        for chunk_number, chunk in enumerate(chunks, start=1):

            all_chunks.append({
                "text": chunk,
                "source": document["source"],
                "chunk_number": chunk_number,
                "page": document.get("page")
            })

    return all_chunks


if __name__ == "__main__":

    print("\nINDUSTRIAL DOCUMENT PROCESSING")
    print("--------------------------------")

    documents = load_documents()

    print("Documents loaded:", len(documents))

    chunks = process_documents()

    print("Total chunks created:", len(chunks))

    for item in chunks:
        print("\nSource:", item["source"])
        print("Chunk:", item["chunk_number"])
        print("Content:", item["text"][:150], "...")
    
    print("\nDOCUMENT PROCESSING COMPLETED!")
