# LangGraph Checkpoint - TLDR

**What it is:** Base interface for LangGraph checkpoint persistence. Enables state management, human-in-the-loop, memory, and more.

## Key Concepts
- **Checkpoint** - Snapshot of graph state at a point in time
- **Thread** - Unique ID for a series of checkpoints (enables multi-tenant apps)
- **Serde** - Serialization/deserialization (default: JsonPlusSerializer)
- **Pending writes** - Stored when nodes fail mid-execution

## Interface
Checkpointers must implement:
- `.put` - Store checkpoint
- `.put_writes` - Store intermediate writes
- `.get_tuple` - Fetch checkpoint
- `.list` - List checkpoints

Async versions: `.aput`, `.aput_writes`, `.aget_tuple`, `.alist`

## Quick Start
```python
from langgraph.checkpoint.memory import InMemorySaver

write_config = {"configurable": {"thread_id": "1", "checkpoint_ns": ""}}
read_config = {"configurable": {"thread_id": "1"}}

checkpointer = InMemorySaver()
checkpointer.put(write_config, checkpoint, {}, {})
checkpointer.get(read_config)
list(checkpointer.list(read_config))
```
