
import sys
import logging
import uuid
import math
from pathlib import Path
from datetime import datetime

import chromadb
from sentence_transformers import SentenceTransformer
from mcp.server.fastmcp import FastMCP


# -------------------------------
# MCP SERVER
# -------------------------------

logging.basicConfig(
    level=logging.ERROR,
    stream=sys.stderr
)

mcp = FastMCP("MCP Smart Tool Assistant")


# -------------------------------
# CHROMADB SETUP
# -------------------------------

BASE_DIR = Path(__file__).resolve().parent
CHROMA_PATH = BASE_DIR / "chroma_db"
CHROMA_PATH.mkdir(parents=True, exist_ok=True)

client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

collection = client.get_or_create_collection(
    name="knowledge_base"
)

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# Add sample documents only when database is empty
if collection.count() == 0:

    sample_documents = [
        "Python is a popular programming language used for AI, machine learning and web development.",
        "RAG stands for Retrieval Augmented Generation. It retrieves relevant information from a knowledge base.",
        "ChromaDB is a vector database used to store embeddings and perform semantic search.",
        "MCP stands for Model Context Protocol. It connects AI applications with external tools and resources."
    ]

    sample_ids = [
        str(uuid.uuid4()) for _ in sample_documents
    ]

    sample_embeddings = embedding_model.encode(
        sample_documents
    ).tolist()

    collection.add(
        documents=sample_documents,
        embeddings=sample_embeddings,
        ids=sample_ids
    )


# =================================
# 1. CALCULATOR TOOLS (6)
# =================================

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a - b


@mcp.tool()
def divide(a: float, b: float) -> str:
    """Divide the first number by the second number."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return str(a / b)


@mcp.tool()
def power(a: float, b: float) -> float:
    """Calculate a raised to the power of b."""
    return a ** b


@mcp.tool()
def square_root(number: float) -> str:
    """Calculate the square root of a non-negative number."""
    if number < 0:
        return "Error: Cannot calculate square root of a negative number."
    return str(math.sqrt(number))


# =================================
# 2. TEXT PROCESSING TOOLS (4)
# =================================

@mcp.tool()
def word_count(text: str) -> int:
    """Count the number of words in a text."""
    return len(text.split())


@mcp.tool()
def character_count(text: str) -> int:
    """Count the total characters including spaces."""
    return len(text)


@mcp.tool()
def uppercase(text: str) -> str:
    """Convert text into uppercase."""
    return text.upper()


@mcp.tool()
def reverse_text(text: str) -> str:
    """Reverse the given text."""
    return text[::-1]


# =================================
# 3. RAG TOOLS (3)
# =================================

@mcp.tool()
def add_document(text: str) -> str:
    """Add a new document to the ChromaDB knowledge base."""

    if not text.strip():
        return "Error: Document cannot be empty."

    document_id = str(uuid.uuid4())

    embedding = embedding_model.encode(
        text
    ).tolist()

    collection.add(
        documents=[text],
        embeddings=[embedding],
        ids=[document_id]
    )

    return f"Document added successfully. ID: {document_id}"


@mcp.tool()
def rag_search(question: str) -> str:
    """Search ChromaDB for information relevant to a question."""

    if collection.count() == 0:
        return "Knowledge base is empty."

    query_embedding = embedding_model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(3, collection.count()),
        include=["documents", "distances"]
    )

    documents = results.get("documents", [[]])[0]
    distances = results.get("distances", [[]])[0]

    if not documents:
        return "No relevant documents found."

    output = []

    for index, document in enumerate(documents):
        output.append(
            f"Result {index + 1}:\n{document}"
        )

    return "\n\n".join(output)


@mcp.tool()
def get_document_count() -> int:
    """Get the total number of documents stored in ChromaDB."""
    return collection.count()


# =================================
# 4. DATE AND TIME TOOLS (2)
# =================================

@mcp.tool()
def get_current_date() -> str:
    """Get the current date."""
    return datetime.now().strftime("%d-%m-%Y")


@mcp.tool()
def get_current_time() -> str:
    """Get the current time."""
    return datetime.now().strftime("%I:%M:%S %p")


# =================================
# 5. UNIT CONVERTER TOOLS (3)
# =================================

@mcp.tool()
def km_to_miles(km: float) -> float:
    """Convert kilometres into miles."""
    return km * 0.621371


@mcp.tool()
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius into Fahrenheit."""
    return (celsius * 9 / 5) + 32


@mcp.tool()
def kg_to_grams(kg: float) -> float:
    """Convert kilograms into grams."""
    return kg * 1000


# =================================
# RUN MCP SERVER
# =================================

if __name__ == "__main__":
    mcp.run()
