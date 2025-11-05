# LangGraph Python SDK - TLDR

**What it is:** Python SDK for interacting with LangGraph Platform REST API.

## Installation
```bash
pip install -U langgraph-sdk
```

## Quick Start
Requires running LangGraph API server (auto-connects to `http://localhost:8123` if using `langgraph-cli`).

```python
from langgraph_sdk import get_client

# Remote server: get_client(url=REMOTE_URL)
client = get_client()

# List assistants (auto-created from registered graphs)
assistants = await client.assistants.search()
agent = assistants[0]

# Create thread
thread = await client.threads.create()

# Stream run
input = {"messages": [{"role": "human", "content": "what's the weather in la"}]}
async for chunk in client.runs.stream(thread['thread_id'], agent['assistant_id'], input=input):
    print(chunk)
```
