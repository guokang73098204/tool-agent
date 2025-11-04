# Tool Agent

A conversational AI agent built with LangChain and LangGraph that can perform various tasks using custom tools. The agent uses OpenAI's language models to understand user requests and intelligently selects and executes the appropriate tools.

## Features

- 🤖 **Interactive Chat Interface**: Natural conversation with an AI assistant
- 🔧 **Custom Tools**: Extensible tool system with multiple built-in tools
- ➕ **Calculator**: Perform arithmetic operations (addition)
- ✖️ **Multiply**: Calculate products of numbers
- 👋 **Greeting**: Personalized greetings
- 🔄 **Streaming Responses**: Real-time streaming of AI responses
- 🔐 **Environment Configuration**: Secure API key management

## Tools Available

The agent comes with the following tools:

1. **calculator(a, b)**: Adds two numbers together
2. **multiply(a, b)**: Multiplies two numbers
3. **say_hello(name)**: Greets a user by name

## Prerequisites

- Python 3.12 or higher
- OpenAI API key
- [uv](https://github.com/astral-sh/uv) package manager (recommended)

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd tool-agent
```

### 2. Install uv (if not already installed)

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. Set up environment variables

Copy the example environment file and add your OpenAI API key:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_api_key_here
```

### 4. Install dependencies

Using uv (recommended):
```bash
uv sync
```

Or using pip:
```bash
pip install -r requirements.txt
```

## Usage

Run the agent:

```bash
uv run main.py
```

Or if using a traditional virtual environment:

```bash
# Activate virtual environment
source .venv/bin/activate  # On macOS/Linux
# or
.\.venv\Scripts\activate  # On Windows

# Run the script
python main.py
```

### Example Interaction

```
Welcome to the Tool Agent. I am your AI assistant Type 'quit' to exit.
you can ask me to perform calculations or chat with me.

You: What is 25 plus 17?
The tool has been called
Assistant: The sum of 25 and 17 is 42.

You: Multiply 8 by 7
The tool has been called
Assistant: The product of 8 and 7 is 56.

You: Say hello to Alice
The tool has been called
Assistant: Hello, Alice!

You: quit
```

## Project Structure

```
tool-agent/
├── main.py              # Main application file with agent logic
├── pyproject.toml       # Project dependencies and metadata
├── .env                 # Environment variables (not in git)
├── .env.example         # Example environment file
├── .gitignore          # Git ignore rules
├── README.md           # This file
└── .venv/              # Virtual environment (not in git)
```

## Configuration

### SSL Certificate Verification

If you're behind a corporate proxy or firewall and encountering SSL certificate errors, the code includes a workaround:

```python
http_client = httpx.Client(verify=False)
model = ChatOpenAI(temperature=0, http_client=http_client)
```

**⚠️ Warning**: Disabling SSL verification is not recommended for production environments. For production use, properly configure SSL certificates.

### Adding Custom Tools

You can easily add your own tools using the `@tool` decorator:

```python
from langchain_core.tools import tool

@tool
def your_custom_tool(parameter: str) -> str:
    """Description of what your tool does"""
    # Your tool logic here
    return "Result"

# Add to the tools list in main()
tools = [calculator, multiply, say_hello, your_custom_tool]
```

## Dependencies

- **langchain**: Core LangChain library for building LLM applications
- **langchain-openai**: OpenAI integration for LangChain
- **langgraph**: Graph-based agent framework
- **python-dotenv**: Environment variable management
- **httpx**: HTTP client library

## Troubleshooting

### SSL Certificate Errors

If you encounter `CERTIFICATE_VERIFY_FAILED` errors:
- The code already includes a workaround for development
- For production, install proper SSL certificates or configure your proxy

### OpenAI API Quota Errors

If you see `429 - You exceeded your current quota`:
- Check your OpenAI account at https://platform.openai.com/account/billing
- Add payment method or credits to your account
- Verify your API key has sufficient quota

### Module Not Found Errors

If you see import errors:
- Make sure you've run `uv sync` or installed dependencies
- Activate your virtual environment if not using `uv run`

## Contributing

Contributions are welcome! Feel free to:
- Add new tools
- Improve existing functionality
- Fix bugs
- Enhance documentation

## License

MIT License - feel free to use this project for your own purposes.

## Acknowledgments

- Built with [LangChain](https://github.com/langchain-ai/langchain)
- Powered by [OpenAI](https://openai.com/)
- Package management by [uv](https://github.com/astral-sh/uv)

## Author

Created as a learning project for building AI agents with custom tools.
