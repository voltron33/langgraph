# New LangGraph.js Project - TLDR

**What it is:** Template for a simple chatbot using LangGraph.js, designed for LangGraph Studio.

## Quick Start
1. Copy environment file:
   ```bash
   cp .env.example .env
   ```
2. Open in LangGraph Studio
3. Customize the code

## What It Does
- Takes user messages
- Maintains conversation history
- Returns responses with context

## Customize
- **Add LLM**: Install from [LangChain.js integrations](https://js.langchain.com/docs/integrations/chat/)
- **Extend graph**: Modify `src/agent/graph.ts`
- **Add tools**: Integrate [custom tools](https://js.langchain.com/docs/how_to/tool_calling)
- **Add RAG**: Connect [external APIs/databases](https://langchain-ai.github.io/langgraphjs/tutorials/rag/langgraph_agentic_rag/)

## Development
- Hot reload enabled
- Edit past state and rerun from previous states
- Create new threads with `+` button
- Integrates with [LangSmith](https://smith.langchain.com/) for tracing

[LangGraph.js docs](https://github.com/langchain-ai/langgraphjs)
