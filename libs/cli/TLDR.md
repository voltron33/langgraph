# LangGraph CLI - TLDR

**What it is:** Official CLI for creating, developing, and deploying LangGraph applications.

## Installation
```bash
pip install langgraph-cli
pip install "langgraph-cli[inmem]"  # For dev mode with hot reloading
```

## Key Commands

**Create new project**
```bash
langgraph new [PATH] --template TEMPLATE_NAME
```

**Dev mode** (hot reload)
```bash
langgraph dev --host 127.0.0.1 --port 2024
```

**Run in Docker**
```bash
langgraph up -p 8123 --watch
```

**Build Docker image**
```bash
langgraph build -t IMAGE_TAG
```

**Generate Dockerfile**
```bash
langgraph dockerfile SAVE_PATH
```

## Configuration (langgraph.json)
```json
{
  "dependencies": ["langchain_openai", "./your_package"],
  "graphs": {
    "my_graph": "./your_package/file.py:graph"
  },
  "env": "./.env",
  "python_version": "3.11"
}
```

[Full docs](https://langchain-ai.github.io/langgraph/cloud/reference/cli/)
