# LangGraph Checkpoint Postgres - TLDR

**What it is:** Postgres-backed checkpoint persistence for LangGraph.

## Installation
```bash
pip install langgraph-checkpoint-postgres
# Optionally: psycopg[binary] for better performance
```

## Quick Start
```python
from langgraph.checkpoint.postgres import PostgresSaver

DB_URI = "postgres://postgres:postgres@localhost:5432/postgres?sslmode=disable"

with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    checkpointer.setup()  # First time only - creates tables

    # Store checkpoint
    checkpointer.put(write_config, checkpoint, {}, {})

    # Load checkpoint
    checkpointer.get(read_config)

    # List checkpoints
    list(checkpointer.list(read_config))
```

## Important
- Call `.setup()` first time to create tables
- Manual connections need `autocommit=True` and `row_factory=dict_row`
- Async version: `AsyncPostgresSaver` with `aput`, `aget`, `alist` methods
