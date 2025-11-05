"""Unit tests for simulation_utils.py"""

import pytest
from unittest.mock import Mock, MagicMock, patch
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.runnables import RunnableLambda

from simulation_utils import (
    langchain_to_openai_messages,
    create_simulated_user,
    add_messages,
    SimulationState,
    create_chat_simulator,
    _prepare_example,
    _swap_roles,
    _coerce_to_message,
    _should_continue,
)


class TestLangchainToOpenaiMessages:
    """Tests for langchain_to_openai_messages function."""

    def test_convert_single_message(self):
        """Test converting a single message."""
        messages = [HumanMessage(content="Hello")]
        result = langchain_to_openai_messages(messages)
        assert len(result) == 1
        assert isinstance(result[0], dict)
        assert result[0]["content"] == "Hello"

    def test_convert_multiple_messages(self):
        """Test converting multiple messages."""
        messages = [
            HumanMessage(content="Hello"),
            AIMessage(content="Hi there!"),
            HumanMessage(content="How are you?"),
        ]
        result = langchain_to_openai_messages(messages)
        assert len(result) == 3
        assert all(isinstance(msg, dict) for msg in result)

    def test_convert_empty_list(self):
        """Test converting an empty list."""
        messages = []
        result = langchain_to_openai_messages(messages)
        assert result == []

    def test_convert_mixed_types(self):
        """Test converting messages with some already as dicts."""
        messages = [
            HumanMessage(content="Hello"),
            {"role": "assistant", "content": "Already a dict"},
        ]
        result = langchain_to_openai_messages(messages)
        assert len(result) == 2
        assert result[1]["content"] == "Already a dict"


class TestCreateSimulatedUser:
    """Tests for create_simulated_user function."""

    def test_create_with_default_llm(self):
        """Test creating simulated user with default LLM."""
        system_prompt = "You are a helpful assistant."
        user = create_simulated_user(system_prompt)
        assert user is not None
        # Verify it's a runnable
        assert hasattr(user, "invoke")

    @patch("simulation_utils.ChatOpenAI")
    def test_create_with_custom_llm(self, mock_chat_openai):
        """Test creating simulated user with custom LLM."""
        mock_llm = Mock()
        mock_llm.with_config = Mock(return_value=mock_llm)
        system_prompt = "You are a customer service agent."

        user = create_simulated_user(system_prompt, llm=mock_llm)
        assert user is not None
        mock_llm.with_config.assert_called_once_with(run_name="simulated_user")


class TestAddMessages:
    """Tests for add_messages function."""

    def test_add_two_lists(self):
        """Test adding two message lists."""
        left = [HumanMessage(content="Hello")]
        right = [AIMessage(content="Hi")]
        result = add_messages(left, right)
        assert len(result) == 2
        assert result[0].content == "Hello"
        assert result[1].content == "Hi"

    def test_add_single_messages(self):
        """Test adding single messages (not in lists)."""
        left = HumanMessage(content="Hello")
        right = AIMessage(content="Hi")
        result = add_messages(left, right)
        assert len(result) == 2
        assert isinstance(result, list)

    def test_add_list_and_single(self):
        """Test adding a list and a single message."""
        left = [HumanMessage(content="Hello")]
        right = AIMessage(content="Hi")
        result = add_messages(left, right)
        assert len(result) == 2

    def test_add_empty_lists(self):
        """Test adding empty lists."""
        result = add_messages([], [])
        assert result == []


class TestSimulationState:
    """Tests for SimulationState TypedDict."""

    def test_valid_state(self):
        """Test creating a valid simulation state."""
        state: SimulationState = {
            "messages": [HumanMessage(content="Test")],
            "inputs": {"key": "value"},
        }
        assert "messages" in state
        assert "inputs" in state
        assert len(state["messages"]) == 1

    def test_state_without_inputs(self):
        """Test creating state without inputs."""
        state: SimulationState = {
            "messages": [HumanMessage(content="Test")],
            "inputs": None,
        }
        assert state["inputs"] is None


class TestPrepareExample:
    """Tests for _prepare_example function."""

    def test_with_input_key(self):
        """Test preparing example with input_key."""
        inputs = {"question": "What is AI?", "context": "some context"}
        result = _prepare_example(inputs, input_key="question")

        assert "messages" in result
        assert "inputs" in result
        assert len(result["messages"]) == 1
        assert result["messages"][0].content == "What is AI?"
        assert "question" not in result["inputs"]
        assert result["inputs"]["context"] == "some context"

    def test_without_input_key(self):
        """Test preparing example without input_key."""
        inputs = {"question": "What is AI?", "context": "some context"}
        result = _prepare_example(inputs, input_key=None)

        assert result["messages"] == []
        assert result["inputs"] == inputs

    def test_missing_input_key_raises_error(self):
        """Test that missing input_key raises ValueError."""
        inputs = {"context": "some context"}
        with pytest.raises(ValueError, match="must contain the provided input key"):
            _prepare_example(inputs, input_key="question")


class TestSwapRoles:
    """Tests for _swap_roles function."""

    def test_swap_ai_to_human(self):
        """Test swapping AI messages to Human messages."""
        state: SimulationState = {
            "messages": [AIMessage(content="Hello")],
            "inputs": {},
        }
        result = _swap_roles(state)

        assert len(result["messages"]) == 1
        assert isinstance(result["messages"][0], HumanMessage)
        assert result["messages"][0].content == "Hello"

    def test_swap_human_to_ai(self):
        """Test swapping Human messages to AI messages."""
        state: SimulationState = {
            "messages": [HumanMessage(content="Hello")],
            "inputs": {},
        }
        result = _swap_roles(state)

        assert len(result["messages"]) == 1
        assert isinstance(result["messages"][0], AIMessage)
        assert result["messages"][0].content == "Hello"

    def test_swap_multiple_messages(self):
        """Test swapping multiple messages."""
        state: SimulationState = {
            "messages": [
                HumanMessage(content="Hello"),
                AIMessage(content="Hi"),
                HumanMessage(content="How are you?"),
            ],
            "inputs": {},
        }
        result = _swap_roles(state)

        assert len(result["messages"]) == 3
        assert isinstance(result["messages"][0], AIMessage)
        assert isinstance(result["messages"][1], HumanMessage)
        assert isinstance(result["messages"][2], AIMessage)


class TestCoerceToMessage:
    """Tests for _coerce_to_message function."""

    def test_coerce_string(self):
        """Test coercing a string to AIMessage."""
        result = _coerce_to_message("Hello, world!")
        assert "messages" in result
        assert len(result["messages"]) == 1
        assert isinstance(result["messages"][0], AIMessage)
        assert result["messages"][0].content == "Hello, world!"

    def test_coerce_ai_message(self):
        """Test coercing an AIMessage (should wrap in dict)."""
        msg = AIMessage(content="Already a message")
        result = _coerce_to_message(msg)
        assert "messages" in result
        assert len(result["messages"]) == 1
        assert result["messages"][0] == msg

    def test_coerce_human_message(self):
        """Test coercing a HumanMessage."""
        msg = HumanMessage(content="Human message")
        result = _coerce_to_message(msg)
        assert "messages" in result
        assert result["messages"][0] == msg


class TestShouldContinue:
    """Tests for _should_continue function."""

    def test_continue_below_max_turns(self):
        """Test that simulation continues below max turns."""
        state: SimulationState = {
            "messages": [
                HumanMessage(content="Hello"),
                AIMessage(content="Hi"),
            ],
            "inputs": None,
        }
        result = _should_continue(state, max_turns=6)
        assert result == "assistant"

    def test_stop_at_max_turns(self):
        """Test that simulation stops at max turns."""
        state: SimulationState = {
            "messages": [HumanMessage(content=f"Message {i}") for i in range(7)],
            "inputs": None,
        }
        result = _should_continue(state, max_turns=6)
        assert result == "__end__"

    def test_stop_on_finished(self):
        """Test that simulation stops when user says FINISHED."""
        state: SimulationState = {
            "messages": [
                HumanMessage(content="Hello"),
                AIMessage(content="FINISHED"),
            ],
            "inputs": None,
        }
        result = _should_continue(state, max_turns=6)
        assert result == "__end__"

    def test_finished_with_whitespace(self):
        """Test FINISHED detection with whitespace."""
        state: SimulationState = {
            "messages": [
                HumanMessage(content="Hello"),
                AIMessage(content="  FINISHED  "),
            ],
            "inputs": None,
        }
        result = _should_continue(state, max_turns=6)
        assert result == "__end__"


class TestCreateChatSimulator:
    """Tests for create_chat_simulator function."""

    def test_create_simulator_basic(self):
        """Test creating a basic chat simulator."""
        # Mock assistant and simulated user
        def mock_assistant(messages):
            return AIMessage(content="Assistant response")

        mock_simulated_user = RunnableLambda(
            lambda x: AIMessage(content="User response")
        )

        simulator = create_chat_simulator(
            assistant=mock_assistant,
            simulated_user=mock_simulated_user,
            input_key="question",
            max_turns=4,
        )

        assert simulator is not None
        assert hasattr(simulator, "invoke")

    def test_simulator_with_custom_should_continue(self):
        """Test creating simulator with custom should_continue."""
        def mock_assistant(messages):
            return AIMessage(content="Response")

        mock_simulated_user = RunnableLambda(
            lambda x: AIMessage(content="User response")
        )

        def custom_should_continue(state):
            return "__end__"

        simulator = create_chat_simulator(
            assistant=mock_assistant,
            simulated_user=mock_simulated_user,
            input_key="question",
            max_turns=4,
            should_continue=custom_should_continue,
        )

        assert simulator is not None

    def test_simulator_without_input_key(self):
        """Test creating simulator without input_key (user starts)."""
        def mock_assistant(messages):
            return AIMessage(content="Response")

        mock_simulated_user = RunnableLambda(
            lambda x: AIMessage(content="User response")
        )

        simulator = create_chat_simulator(
            assistant=mock_assistant,
            simulated_user=mock_simulated_user,
            input_key=None,
            max_turns=4,
        )

        assert simulator is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
