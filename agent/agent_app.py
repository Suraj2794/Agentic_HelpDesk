import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain.memory import ConversationBufferMemory
import re
from langgraph.prebuilt import create_react_agent

import asyncio
import os
from dotenv import load_dotenv
from utils.prompt import SYSTEM_PROMPT
from utils.helper import *
from utils.load_llm import get_llm
from utils.load_tool import get_tools

load_dotenv()

# Access variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")  # default if missing
BASE_URL = os.getenv("BASE_URL")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "512"))
TOOL_URL = os.getenv("TOOL_URL")
MEMORY_WINDOW = int(os.getenv("MEMORY_WINDOW", "5"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
llm = get_llm(
    model_name=MODEL_NAME,
    temperature=TEMPERATURE,
    max_tokens=MAX_TOKENS,
    api_key=OPENAI_API_KEY,
    base_url=BASE_URL,
)


react_agent = None
tools = None
memory = None

@app.on_event("startup")
async def startup_event():
    global react_agent, memory
    global tools
    tools = await get_tools(tool_url=TOOL_URL)
    memory = ConversationBufferMemory(return_messages=True, memory_key="chat_history", k=MEMORY_WINDOW)
    react_agent = create_react_agent(llm, tools)
    # print(tools)


@app.get("/tools")
async def tools_info():
    global tools
    return [{"name": t.name, "description": t.description} for t in tools]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    global react_agent
    user_query = req.user_query
    decision = "Knowledge Base"

    tool_calls, reasoning_blocks, tool_outputs = [], [], []
    final_response = ""

    chat_history = memory.load_memory_variables({})["chat_history"]
    # Step 2: Based on decision, either call tools or answer directly

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *chat_history,  # Include previous messages
        {"role": "user", "content": user_query},
    ]
    
    agent_response = await react_agent.ainvoke({"messages": messages})
    tool_calls, reasoning_blocks, tool_outputs = extract_tool_calls_and_reasoning(
        agent_response
    )
    final_response = extract_final_response(agent_response)

    if tool_calls:
        decision = "tool_called stock and weather "
    else:
        decision = "General Query"

    return ChatResponse(
        decision=decision,
        reasoning="",
        tool_calls=tool_calls,
        tool_outputs=tool_outputs,
        reasoning_blocks=reasoning_blocks,
        final_response=final_response,
    )