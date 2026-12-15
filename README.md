# Web Building Agent

A command-line AI agent that builds websites for you. Describe the site you want in plain language, and the agent plans, researches, and writes the HTML, CSS, and JavaScript files into a local workspace folder.

Built with [LangGraph](https://github.com/langchain-ai/langgraph) and [LangChain](https://github.com/langchain-ai/langchain), powered by a DeepSeek model through its API.

## Features

- **Conversational building**: chat with the agent, ask for changes, and iterate on your site.
- **Project folders**: each build gets its own appropriately named folder inside `workspace/`, unless you tell it to work in an existing one.
- **Web research**: the agent can fetch web pages to look things up while building.
- **File tools**: it can write, read, and list files in the workspace to create and revise your site.
- **Design defaults**: it aims for a consistent color palette, responsive layouts, and smooth performance.
- **Prompt-driven**: it only builds when asked, and otherwise responds to your message and asks what you'd like built.

## How It Works

The agent is a simple LangGraph loop with two nodes:

```
        ┌──────────┐   tool calls?   ┌───────────┐
START → │ llm_call │ ──── yes ─────→ │ tool_node │
        └──────────┘ ←────────────── └───────────┘
              │ no
              ↓
             END
```

1. `llm_call` sends the system prompt and conversation history to the model.
2. If the model requests tools, `tool_node` runs them and returns the results to the model.
3. This repeats until the model replies without a tool call, then the final message is printed.

## Project Structure

```
.
├── main.py        # LangGraph graph, system prompt, and interactive chat loop
├── agent.py       # Model setup and tool definitions
├── workspace/     # Generated websites (created automatically)
└── .env           # Your API key (not committed)
```

## Tools

| Tool | Description |
| --- | --- |
| `write_file` | Creates or overwrites a file in the workspace |
| `read_file` | Reads a file from the workspace |
| `list_files` | Lists files and sub-folders, optionally recursively |
| `get_link_content` | Fetches the content of a URL for research |

## Requirements

- Python 3.10+
- A [DeepSeek API key](https://platform.deepseek.com/)

## Installation

```bash
source python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
<venv> pip install uv
<venv> uv sync
```

## Configuration

Create a `.env` file in the project root:

```env
DEEPSEEK_API_KEY=your_api_key_here
```

The model and its settings are defined in `agent.py`:

```python
base_model = init_chat_model(
    model='deepseek-v4-pro',
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url='https://api.deepseek.com',
    reasoning_effort='high',
)
```

Change `model`, `base_url`, or `reasoning_effort` to use a different model or provider.

## Usage

```bash
python main.py
```

You'll be prompted for a message:

```
Enter Message: Build me a landing page for a coffee shop called Bean There
Thinking...
```

The agent will plan, create a project folder under `workspace/`, write the files, and reply with a summary. Open the generated `index.html` in your browser to view the result. You can keep chatting to request changes, such as "make the header darker" or "add a contact section".

To ask for the raw source instead of files, say so explicitly, for example "Show me the raw HTML".

## Customization

- **Behavior**: edit the system prompt in `llm_call_node` in `main.py` to change the agent's style, rules, or default design preferences.
- **Tools**: add a new function decorated with `@tool` in `agent.py` and append it to the `tools` list.
- **Output location**: change `SITE_DIR` in `agent.py` to write somewhere other than `workspace/`.
- **Recursion limit**: the agent loop is capped at 100 steps per message (`recursion_limit` in `main.py`). Raise it for larger builds.

## Notes and Limitations

- The agent can read and write files and fetch URLs, so review what it produces before publishing or deploying it.
- Using the API incurs costs based on your provider's pricing.
- Conversation history is kept in memory only and resets when you restart the program.

## Contributing

Issues and pull requests are welcome. For larger changes, please open an issue first to discuss what you'd like to change.
