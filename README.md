# MCP Smart Tool Assistant 🚀

An AI-powered tool integration project built using **Python, Model Context Protocol (MCP), FastMCP, and ChromaDB**.

This project provides 18 custom MCP tools that allow Claude Desktop to perform mathematical calculations, text processing, knowledge retrieval, date and time operations, and unit conversions.

## 🎯 Project Overview

The MCP Smart Tool Assistant connects Claude Desktop with custom Python functions through the Model Context Protocol.

It combines multiple tools into a single MCP server, making it easier to perform different tasks using natural language prompts.

## ✨ Features – 18 MCP Tools

### 1. Calculator Tools (6)

| Tool Name | Description |
|---|---|
| `add(a, b)` | Adds two numbers |
| `multiply(a, b)` | Multiplies two numbers |
| `subtract(a, b)` | Subtracts two numbers |
| `divide(a, b)` | Divides two numbers |
| `power(a, b)` | Calculates power |
| `square_root(number)` | Calculates square root |

### 2. Text Processing Tools (4)

| Tool Name | Description |
|---|---|
| `word_count(text)` | Counts words |
| `character_count(text)` | Counts characters |
| `uppercase(text)` | Converts text to uppercase |
| `reverse_text(text)` | Reverses text |

### 3. RAG Knowledge Retrieval Tools (3)

| Tool Name | Description |
|---|---|
| `add_document(text)` | Adds documents to ChromaDB |
| `rag_search(question)` | Retrieves relevant information |
| `get_document_count()` | Counts stored documents |

### 4. Date and Time Tools (2)

| Tool Name | Description |
|---|---|
| `get_current_date()` | Returns the current date |
| `get_current_time()` | Returns the current time |

### 5. Unit Converter Tools (3)

| Tool Name | Description |
|---|---|
| `km_to_miles(km)` | Converts kilometres to miles |
| `celsius_to_fahrenheit(celsius)` | Converts Celsius to Fahrenheit |
| `kg_to_grams(kg)` | Converts kilograms to grams |

## 🛠️ Technologies Used

- Python
- Model Context Protocol (MCP)
- FastMCP
- ChromaDB
- Sentence Transformers
- Claude Desktop

## 📁 Project Structure

```text
MCP-Smart-Tool-Assistant/
│
├── server.py
├── chroma_db/
│   └── Vector database files
│
└── README.md
```

**Note:** The `chroma_db` directory is automatically created when the server runs. It stores the persistent knowledge base.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/MahaSruthy/MCP-Smart-Tool-Assistant.git
```

### Step 2: Navigate to the Project Folder

```bash
cd MCP-Smart-Tool-Assistant
```

### Step 3: Install Dependencies

```bash
python -m pip install mcp chromadb sentence-transformers
```

### Step 4: Run the MCP Server

```bash
python server.py
```

The Sentence Transformer model will load during the first run. An internet connection may be required to download it initially.

## 🔌 Claude Desktop Integration

Open the Claude Desktop configuration file:

```text
%APPDATA%\Claude\claude_desktop_config.json
```

Add the following configuration inside `mcpServers`:

```json
{
  "mcpServers": {
    "MCPSmartToolAssistant": {
      "command": "C:\\Users\\knmah\\AppData\\Local\\Programs\\Python\\Python313\\python.exe",
      "args": [
        "D:\\AI training\\mcp\\server.py"
      ]
    }
  }
}
```

**Important:** Update the Python executable and server paths according to your system.

Save the file and completely restart Claude Desktop.

## 💬 Example Prompts

Try these prompts in Claude Desktop:

**Calculator**
- Add 125 and 75.
- Multiply 25 and 8.
- Divide 144 by 12.
- Calculate 5 raised to the power of 3.

**Text Processing**
- Count the words in a sentence.
- Convert a sentence into uppercase.
- Reverse a given text.

**RAG**
- Add a new document about Machine Learning.
- Search the knowledge base for information about Python.
- Find the total number of stored documents.

**Date and Time**
- What is today's date?
- What is the current time?

**Unit Conversion**
- Convert 100 kilometres into miles.
- Convert 37 Celsius into Fahrenheit.
- Convert 2.5 kilograms into grams.

## 🧠 How It Works

1. Claude Desktop connects to the MCP server.
2. FastMCP exposes Python functions as MCP tools.
3. Claude selects the appropriate tool based on the user's request.
4. The Python function executes the requested operation.
5. For RAG, Sentence Transformers generates embeddings.
6. ChromaDB stores documents and retrieves relevant information through semantic search.
7. The tool result is returned to Claude Desktop.

## 📚 Key Learning Outcomes

- Understanding Model Context Protocol.
- Creating MCP servers using FastMCP.
- Integrating Python tools with Claude Desktop.
- Implementing semantic search with ChromaDB.
- Understanding embeddings and vector databases.
- Building reusable tool functions.
- Organizing multiple tools in a single MCP server.

## 🔮 Future Enhancements

- Integrate Ollama for local LLM-based answer generation.
- Support PDF document uploads.
- Add more advanced RAG capabilities.
- Implement additional AI-powered tools.
- Build a web-based user interface.
- Add document deletion and update functionality.

## 👩‍💻 Author

**Maha Sruthy K N**

Computer Science and Engineering Student

GitHub: [MahaSruthy](https://github.com/MahaSruthy)

---

⭐ If you find this project useful, consider giving the repository a star!

#MCP #Python #FastMCP #ChromaDB #RAG #ClaudeDesktop #GenerativeAI
