# LangGraph Learning Project

A comprehensive learning project exploring LangGraph and LangChain to build sophisticated AI agents and agentic applications.

## Overview

This project demonstrates various LangGraph concepts and patterns for building intelligent agents, including:
- Basic state graphs and workflow automation
- Conditional logic and branching in graphs
- Chat applications with memory
- Tool integration and function calling
- AI agents with tool use capabilities
- Human-in-the-loop (HITL) workflows
- Integration with LangSmith for debugging and monitoring

## Requirements

- Python 3.11+
- OpenAI API key (or Google GenAI key)
- LangChain and LangGraph libraries

## Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd langraph
```

2. **Set up a Python environment:**
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies:**
```bash
uv sync
# or
pip install -r requirements.txt
```

4. **Configure environment variables:**
Create a `.env` file in the project root with your API keys:
```
OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_genai_api_key
LANGSMITH_API_KEY=your_langsmith_api_key
```

## Project Structure

### Notebooks (Interactive Learning)

1. **1.simple-graph.ipynb** - Introduction to basic LangGraph concepts
   - Creating simple state graphs
   - Adding nodes and edges
   - Basic graph execution

2. **2.graph_with_condition.ipynb** - Conditional logic in graphs
   - Branching based on state conditions
   - Routing to different nodes
   - Decision trees

3. **3.chatbot.ipynb** - Building a simple chatbot
   - Maintaining conversation state
   - Multi-turn conversations
   - Message management

4. **4.tool_call.ipynb** - Integrating tools and functions
   - Tool definitions and binding
   - Function calling with AI models
   - Tool output handling

5. **5.tool_call_agent.ipynb** - Advanced tool use with agents
   - Building autonomous agents
   - ReAct pattern implementation
   - Multi-step tool chains

6. **6.memory.ipynb** - Memory and state persistence
   - Conversation history management
   - Long-term memory patterns
   - State checkpointing

7. **7.langsmith.ipynb** - LangSmith integration
   - Debugging and monitoring
   - Performance tracing
   - Logging and analytics

8. **8.HITL.py** - Human-in-the-loop workflows
   - User interaction points
   - Interrupts and confirmations
   - Stock trading agent example

### Scripts

- **main.py** - Entry point for the project
- **requirements.txt** - Python dependencies (auto-generated from pyproject.toml)

## Key Features

### AI Agents
- Tool-calling agents with LangChain integration
- Support for multiple LLM providers (OpenAI, Google GenAI)
- Function calling with typed parameters

### State Management
- Type-safe state definitions using TypedDict
- Message accumulation patterns
- State persistence and checkpointing

### Human-in-the-Loop
- Interrupt points for user confirmation
- Decision-making workflows
- Interactive process control

### Monitoring & Debugging
- LangSmith integration for tracing
- Structured logging
- Performance monitoring

## Quick Start

### Run a Simple Example

```bash
# Run the main script
python main.py

# Or execute a notebook
jupyter notebook 1.simple-graph.ipynb
```

### Example: Stock Trading Agent (HITL)

```bash
uv run 8.HITL.py
```

This demonstrates:
- Tool definitions (get stock price, buy stocks)
- LLM tool binding
- Human-in-the-loop decisions with interrupts
- State graph construction

## Dependencies

Key libraries:
- **langgraph** - Framework for building agentic systems
- **langchain** - LLM and tool abstractions
- **langchain-openai** - OpenAI integration
- **langchain-google-genai** - Google GenAI integration
- **langsmith** - Debugging and monitoring
- **openai** - OpenAI API client
- **python-dotenv** - Environment variable management

See `pyproject.toml` for complete dependency list.

## Configuration

### Environment Variables

- `OPENAI_API_KEY` - Your OpenAI API key
- `GOOGLE_API_KEY` - Your Google GenAI API key (optional)
- `LANGSMITH_API_KEY` - Your LangSmith API key (optional)
- `LANGSMITH_TRACING` - Set to "true" to enable tracing (optional)

## Usage Tips

1. **Start with the basics** - Begin with `1.simple-graph.ipynb`
2. **Progress gradually** - Follow the numbered notebooks in order
3. **Experiment** - Modify code and observe the behavior
4. **Monitor with LangSmith** - Enable tracing to debug complex workflows
5. **Try HITL workflows** - See how interrupts can add human control

## Troubleshooting

### API Key Issues
- Ensure `.env` file is properly formatted
- Verify API keys are valid and have appropriate permissions
- Check that `python-dotenv` is installed

### Module Import Errors
- Reinstall dependencies: `uv sync`
- Verify Python version is 3.11+
- Check virtual environment is activated

### Notebook Kernel Issues
- Restart Jupyter kernel if dependencies change
- Clear notebook outputs and re-run cells
- Verify notebook is using the correct Python environment

## Learning Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [LangSmith Documentation](https://docs.smith.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

## License

MIT License - See LICENSE file for details

## Contributing

This is a learning project. Feel free to:
- Modify examples
- Add your own experiments
- Submit feedback or improvements

---

**Happy Learning with LangGraph! 🚀**
