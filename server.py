import os
import sys
import logging
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer
from mcp.server.fastmcp import FastMCP


# ==========================================
# 1. CREATE MCP SERVER
# ==========================================

mcp = FastMCP("Simple Calculator")


# ==========================================
# 2. CONFIGURE LOGGING
# ==========================================

logging.basicConfig(
    level=logging.WARNING,
    stream=sys.stderr
)


# ==========================================
# 3. CONFIGURE CHROMADB
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

CHROMA_PATH = BASE_DIR / "chroma_db"

CHROMA_PATH.mkdir(parents=True, exist_ok=True)

client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

collection = client.get_or_create_collection(
    name="knowledge"
)


# ==========================================
# 4. LOAD EMBEDDING MODEL
# ==========================================

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# ==========================================
# 5. SAMPLE KNOWLEDGE DOCUMENTS
# ==========================================

documents = [
    "RAG stands for Retrieval Augmented Generation.",

    "RAG combines information retrieval "
    "with language generation.",

    "ChromaDB is a vector database used "
    "to store and retrieve embeddings.",

    "Embeddings convert text into numerical vectors.",

    "Semantic search finds information based "
    "on the meaning of the text.",

    "The RAG pipeline includes document loading, "
    "chunking, embedding, retrieval and generation.",

    "Large Language Models generate human-like "
    "responses based on the provided context."
]


# ==========================================
# 6. STORE DOCUMENTS IN CHROMADB
# ==========================================

if collection.count() == 0:

    embeddings = model.encode(
        documents,
        show_progress_bar=False
    ).tolist()

    collection.add(
        ids=[
            f"doc{i}" for i in range(len(documents))
        ],
        documents=documents,
        embeddings=embeddings
    )


# ==========================================
# TOOL 1: ADDITION
# ==========================================

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""

    return a + b


# ==========================================
# TOOL 2: MULTIPLICATION
# ==========================================

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""

    return a * b


# ==========================================
# TOOL 3: SUBTRACTION
# ==========================================

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract the second number from the first."""

    return a - b


# ==========================================
# TOOL 4: RAG SEARCH
# ==========================================

@mcp.tool()
def rag_search(question: str) -> str:
    """
    Search the ChromaDB knowledge base
    and retrieve relevant information.
    """

    if collection.count() == 0:
        return "Knowledge base is empty."

    # Convert question into embedding
    query_embedding = model.encode(
        [question],
        show_progress_bar=False
    ).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(3, collection.count()),
        include=["documents", "distances"]
    )

    retrieved_docs = results.get("documents", [[]])[0]

    if not retrieved_docs:
        return "No relevant information found."

    # Prepare retrieved context
    context = "\n".join(
        f"- {doc}" for doc in retrieved_docs
    )

    return (
        f"Question: {question}\n\n"
        f"Retrieved Information:\n{context}"
    )


# ==========================================
# 7. START MCP SERVER
# ==========================================

if __name__ == "__main__":

    mcp.run()
