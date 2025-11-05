# LangGraph - TLDR

**What it is:** Low-level orchestration framework for building stateful, long-running AI agents.

**Trusted by:** Klarna, Replit, Elastic, and more.

## Quick Start
```bash
pip install -U langgraph
```

```python
from langgraph.prebuilt import create_react_agent

agent = create_react_agent(
    model="anthropic:claude-3-7-sonnet-latest",
    tools=[get_weather],
    prompt="You are a helpful assistant"
)
agent.invoke({"messages": [{"role": "user", "content": "what is the weather in sf"}]})
```

## Core Benefits
- **Durable execution** - Persist through failures, resume automatically
- **Human-in-the-loop** - Inspect and modify agent state during execution
- **Comprehensive memory** - Short-term and long-term persistent memory
- **Debugging** - Deep visibility with LangSmith
- **Production-ready** - Scalable deployment infrastructure

## Ecosystem
- **LangSmith** - Agent evals and observability
- **LangGraph Platform** - Deploy and scale agents
- **LangChain** - Integrations and components

## Resources
- [Quickstart](https://langchain-ai.github.io/langgraph/agents/agents/)
- [Tutorials](https://langchain-ai.github.io/langgraph/tutorials/get-started/1-build-basic-chatbot/)
- [Guides](https://langchain-ai.github.io/langgraph/how-tos/)
- [LangChain Academy](https://academy.langchain.com/courses/intro-to-langgraph) - Free course
- [JS version](https://github.com/langchain-ai/langgraphjs)
