# 🛠 Langchain MCP Py (Ollama + LangChain + FastAPI)
⚠️ **Disclaimer**: This project is for testing and study purposes only.
It is not production-ready — error handling, security, and scaling concerns are intentionally minimal so you can focus on learning the concepts.

This is a minimal backend demonstrating tool routing with LangChain and Ollama LLMs.

It takes a raw user query, uses an LLM to decide which tool to run (Weather, News, or Math), and returns the tool’s result — all wrapped in a simple FastAPI service you can test with curl or Postman.

## 🚀 Features
- Local-first AI — runs on your machine with Ollama, no API keys required.
- LangChain routing logic — decides the best tool for each query.
- FastAPI backend — easily testable from Postman or curl.
- Error-safe JSON parsing — handles messy model outputs.
- Lightweight — works on M1/M2 Macs with small models like `gemma:2b`.

## 📦 Requirements
- Python 3.10+
- Ollama installed and running locally
- pip for dependencies
- Recommended model:
  - `gemma:2b` (small, fast, under 2GB)

You can swap for `phi`, `llama3`, or `mistral` depending on available RAM.

## 🔧 Installation

### 1. Clone the repo
```bash
git clone git@github.com:tunamsyar/langchain-mcp-py.git
cd langchain-mcp-py
```

### 2. Create a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\Scripts\activate    # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
requirements.txt
```

## 🧠 How it Works

**Flow**
```
User query → sent to /ask.

Router Prompt (LangChain) → model picks a tool (WeatherTool, NewsTool, MathTool).

Tool Execution → function runs with parsed input.

Result → returned as JSON.
```

Example prompt:

```plaintext

You are a routing assistant for a tool-based system.
Available tools:
1. WeatherTool — input: city name (string)
2. NewsTool — input: topic (string)
3. MathTool — input: math expression (string)

User query: "What's the weather in Tokyo?"

Respond ONLY in valid JSON:
{
    "tool": "WeatherTool",
    "input": "Tokyo"
}
```

## ▶️ Running the Backend
Start the server:

```bash
uvicorn app.main:app --reload --port 8000
```

## 📡 Testing

### 1. Health check

```bash

curl http://127.0.0.1:8000/
# {"message":"MCP-style LangChain backend is running!"}
```

### 2. Ask a question

```bash
curl -X POST "http://127.0.0.1:8000/ask" \
     -H "Content-Type: application/json" \
     -d '{"query": "Give me news about Terminator"}'
```

Example response:

```json
{"answer":"Terminator reboot in development at Paramount..."}
```

## 🛠 Configuration

Edit app/llm.py to change models:

```python
from langchain_community.llms import Ollama

def get_llm():
    return Ollama(model="gemma:2b", temperature=0)
```

Swap gemma:2b for:
- `phi`
- `mistral`
- `llama3`
- `qwen2`

## 📂 Project Structure
```bash
app/
 ├── main.py         # FastAPI entrypoint
 ├── router.py       # LLM routing logic
 ├── llm.py          # Ollama model loader
 ├── tools.py        # Weather, News, Math functions
 └── __init__.py
requirements.txt
README.md
```

## ⚡ Tips for M1/M2 Mac
Use small models (`gemma:2b`, `phi`, `qwen:1.5b`) to avoid RAM issues.

Ollama stores models in `~/.ollama/models.`

Run `ollama run gemma:2b` once to pull before starting the API.

## 📜 License
MIT — free to use, modify, and share.

