# MCP Calculator & RAG Knowledge Assistant

A beginner-friendly **Model Context Protocol (MCP)** mini project built using Python, FastMCP, and ChromaDB. This project provides calculator tools and Retrieval-Augmented Generation (RAG) based knowledge retrieval through Claude Desktop.

## 🚀 Project Overview

This project creates an MCP server that allows Claude Desktop to access custom Python tools.

It includes three mathematical operations and one knowledge retrieval tool using ChromaDB.

## ✨ Features

| Tool | Description |
|---|---|
| `add(a, b)` | Adds two numbers |
| `multiply(a, b)` | Multiplies two numbers |
| `subtract(a, b)` | Subtracts one number from another |
| `rag_search(question)` | Retrieves relevant information from ChromaDB |

## 🛠️ Technologies Used

- Python
- Model Context Protocol (MCP)
- FastMCP
- ChromaDB
- Sentence Transformers
- Claude Desktop

## 📁 Project Structure

```text
MCP/
│
├── server.py
├── chroma_db/
└── README.md
```

**Note:** The `chroma_db` folder stores the persistent vector database and may be created automatically when the server runs.

## ⚙️ Installation and Setup

### Step 1: Install Python Dependencies

Open the terminal and run:

```bash
python -m pip install mcp chromadb sentence-transformers
```

### Step 2: Run the MCP Server

Navigate to your project folder:

```bash
cd /d "D:\AI training\mcp"
```

Run the server:

```bash
python server.py
```

### Step 3: Configure Claude Desktop

Open the Claude Desktop configuration file:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Add the following configuration under `mcpServers`:

```json
{
  "mcpServers": {
    "CalculatorMCP": {
      "command": "C:\\Users\\knmah\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
      "args": [
        "D:\\AI training\\mcp\\server.py"
      ]
    }
  }
}
```

**Important:** Update the Python executable path if Python is installed in a different location.

### Step 4: Restart Claude Desktop

1. Completely close Claude Desktop.
2. Open Claude Desktop again.
3. Check whether the CalculatorMCP server is connected.
4. Start asking Claude to use the available tools.

## 💡 Example Prompts

Try these prompts in Claude Desktop:

**Calculator Tools**

- Add 25 and 15.
- Multiply 10 and 5.
- Subtract 20 from 50.

**RAG Tool**

- Search the knowledge base for information about Python.
- Find relevant information about machine learning.
- Retrieve information about the documents stored in the knowledge base.

## 🧠 How It Works

1. Claude Desktop connects to the MCP server.
2. The MCP server exposes Python functions as tools.
3. Claude can select the appropriate tool based on the user's request.
4. Calculator tools perform mathematical operations.
5. The RAG tool converts the question into an embedding and searches ChromaDB for relevant information.
6. The retrieved information is returned to Claude.

## 🎯 Learning Outcomes

- Understanding Model Context Protocol (MCP).
- Creating MCP servers using FastMCP.
- Connecting custom tools with Claude Desktop.
- Implementing mathematical operations as MCP tools.
- Understanding vector databases and embeddings.
- Performing semantic search using ChromaDB.

## 🔮 Future Enhancements

- Add division and power operations.
- Add document upload functionality.
- Add more RAG search capabilities.
- Integrate an LLM for answer generation.
- Add text processing and unit conversion tools.

## 👩‍💻 Author

**Maha Sruthy K N**

Computer Science and Engineering Student

---

⭐ If you find this project useful, consider giving it a star!
