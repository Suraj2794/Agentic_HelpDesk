# 🧠 AI Agent Project

This project demonstrates an **AI Agent** built with **LangChain + FastAPI + MCP tools**.  
It exposes a FastAPI app with a `/chat` endpoint, and connects to local MCP tools (stock price & weather). \
MCP runs in 8000 port and  main ReAcT agent runs in 8001 port. \

Currently this project is using Modal lambda service to run OpenAI Compatible chat llm Qwen-3. If you want to run this project you can host your compatible opensource llm for the same and replace the url in .env file.

We have also used PyDantic Checks for DataClasses.

---

## 🚀 How to Run

### 1. Install dependencies
Create a virtual environment and install required packages:

```bash
python -m venv task_env
source task_env/bin/activate   # (Linux/Mac)
task_env\Scripts\activate      # (Windows)

pip install -r requirements.txt

```

``` bash
ai_agent_main/
├─ agent/               # FastAPI app + React agent
│  ├─ __init__.py
│  └─ agent_app.py
├─ tools/               # MCP tool definitions
│  ├─ __init__.py
│  ├─ stock_tool.py
│  ├─ weather_tool.py
│  └─ tools_mcp.py
├─ utils/               # Helper functions, prompt, LLM & tool loaders
│  ├─ __init__.py
│  ├─ helper.py
│  ├─ load_llm.py
│  ├─ load_tool.py
│  └─ prompt.py
├─ main.py              # Entrypoint to start FastAPI server
├─ requirements.txt     # Python dependencies
└─ .env                 # Environment variables (API keys etc.)
```

### Start the MCP Server
MCP server should be started so that main agent can be connected with the available tools

```bash
python tools/tools_mcp.py
```

## Run the agent with tools support by running

```bash
python main.py
```

Once Started you can fire the chat query using this curl command
\
Get Stock information
```bash
curl -X POST "http://localhost:8001/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_query": "Give me adani stock information?"}'
```

Get weather Report
``` bash
curl -X POST "http://localhost:8001/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_query": "Give me the weather report on Bengaluru?"}'

```
General Question Query

```bash
curl -X POST "http://localhost:8001/chat" \
  -H "Content-Type: application/json" \
  -d '{"user_query": "Explain newton third law of motion?"}'
```


### Env config and Requirements

```bash

OPENAI_API_KEY=sk-xxx          # or "not-needed" for OSS models
MODEL_NAME=gpt-4o-mini         # default model
BASE_URL=http://localhost:8000 # optional: OpenAI-compatible endpoint
TEMPERATURE=0.7
MAX_TOKENS=512
TOOL_URL=http://localhost:8000 # MCP server URL
WEATHERAPI_KEY=your_weather_api_key

```

```css
fastapi==0.117.1
langchain_core==0.3.76
langchain_mcp_adapters==0.1.10
langchain_openai==0.3.33
langgraph==0.6.7
mcp==1.15.0
pydantic==2.11.9
python-dotenv==1.1.1
Requests==2.32.5
uvicorn==0.37.0
yfinance==0.2.66
```





