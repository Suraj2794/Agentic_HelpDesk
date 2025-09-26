# from agent.agent_app import app
# from agent import agent_app
import uvicorn

if __name__ == "__main__":
    uvicorn.run("agent.agent_app:app", host="0.0.0.0", port=8001, reload=True)
