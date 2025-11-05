# Chatbot Simulation & Evaluation

## TLDR

This module provides utilities for **automated chatbot testing** using AI-powered simulated users. It creates realistic multi-turn conversations between your chatbot and a simulated user, enabling systematic evaluation and testing without manual interaction.

### What it does:
- 🤖 **Simulated Users**: Creates AI-powered users that interact naturally with your chatbot
- 🔄 **Multi-turn Conversations**: Automatically manages back-and-forth dialogue up to a configurable number of turns
- 📊 **Evaluation Framework**: Enables systematic testing and evaluation of chatbot behavior
- 🏗️ **LangGraph Integration**: Uses state graphs to orchestrate the conversation flow

### Key Components:

#### `create_simulated_user(system_prompt, llm=None)`
Creates an AI agent that acts as a user based on a system prompt.

```python
simulated_user = create_simulated_user(
    system_prompt="You are a customer asking about product returns.",
    llm=ChatOpenAI(model="gpt-4")
)
```

#### `create_chat_simulator(assistant, simulated_user, input_key, max_turns=6)`
Creates a complete simulation that alternates between your chatbot and the simulated user.

```python
simulator = create_chat_simulator(
    assistant=my_chatbot,
    simulated_user=simulated_user,
    input_key="question",
    max_turns=10
)

# Run simulation
result = simulator.invoke({"question": "I need to return a product"})
```

### Use Cases:
- **Automated Testing**: Test chatbot responses across various scenarios
- **Quality Assurance**: Ensure consistent behavior before deployment
- **A/B Testing**: Compare different chatbot implementations
- **Regression Testing**: Verify that changes don't break existing functionality
- **LangSmith Integration**: Evaluate chatbots at scale with LangSmith datasets

### How It Works:

1. **Initialization**: Provide your chatbot assistant and a simulated user
2. **Conversation Loop**: The simulator alternates between:
   - Assistant responds to the user's message
   - Simulated user responds to the assistant
3. **Termination**: Stops after max turns or when user says "FINISHED"
4. **Output**: Returns full conversation history for analysis

### File Structure:
- `simulation_utils.py` - Core utilities for creating and running simulations
- `agent-simulation-evaluation.ipynb` - Example notebook (moved to docs)
- `langsmith-agent-simulation-evaluation.ipynb` - LangSmith integration example (moved to docs)

### Requirements:
- `langgraph` - For state graph orchestration
- `langchain-core` - Message types and prompts
- `langchain-openai` - Default LLM provider (customizable)

### Notes:
The notebooks in this directory have been moved to the [main documentation](https://github.com/langchain-ai/langgraph/tree/main/docs/docs/tutorials/chatbot-simulation-evaluation). Refer there for complete examples and tutorials.
