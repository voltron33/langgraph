# LangGraph Prebuilt - TLDR

**What it is:** High-level APIs for creating LangGraph agents and tools. Bundled with `langgraph` - don't install separately.

## ReAct Agent
```python
from langgraph.prebuilt import create_react_agent
from langchain_anthropic import ChatAnthropic

def search(query: str):
    """Call to surf the web."""
    return "It's 90 degrees and sunny."

app = create_react_agent(
    ChatAnthropic(model="claude-3-7-sonnet-latest"),
    tools=[search]
)
app.invoke({"messages": [{"role": "user", "content": "what is the weather in sf"}]})
```

## ToolNode
Executes tool calls:
```python
from langgraph.prebuilt import ToolNode

tool_node = ToolNode([search])
tool_node.invoke({"messages": [ai_message]})
```

## ValidationNode
Validates tool calls against pydantic schema:
```python
from langgraph.prebuilt import ValidationNode
from pydantic import BaseModel, field_validator

class SelectNumber(BaseModel):
    a: int
    @field_validator("a")
    def a_must_be_meaningful(cls, v):
        if v != 37:
            raise ValueError("Only 37 is allowed")
        return v

validation_node = ValidationNode([SelectNumber])
```

## Agent Inbox
Schemas for human interrupts - [Learn more](https://github.com/langchain-ai/agent-inbox)
