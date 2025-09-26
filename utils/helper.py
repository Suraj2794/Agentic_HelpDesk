from utils.data_class import *
import re


def extract_tool_calls_and_reasoning(response):
    tool_calls, reasoning_blocks, tool_outputs = [], [], []
    if isinstance(response, dict) and "messages" in response:
        for msg in response["messages"]:
            if hasattr(msg, "tool_calls") and msg.tool_calls:
                for tool_call in msg.tool_calls:
                    tool_calls.append(
                        ToolCall(
                            name=tool_call.get("name", ""),
                            args=tool_call.get("args", {}),
                            id=tool_call.get("id", ""),
                            type=tool_call.get("type", "tool_call"),
                        )
                    )
            if hasattr(msg, "name") and hasattr(msg, "content"):
                if msg.__class__.__name__ == "ToolMessage":
                    tool_outputs.append(
                        ToolOutput(
                            tool_name=msg.name,
                            content=msg.content,
                            tool_call_id=getattr(msg, "tool_call_id", ""),
                        )
                    )
            if hasattr(msg, "content") and isinstance(msg.content, str):
                think_matches = re.findall(
                    r"<think>(.*?)</think>", msg.content, re.DOTALL
                )
                reasoning_blocks.extend(
                    [ReasoningBlock(content=m.strip()) for m in think_matches]
                )
    return tool_calls, reasoning_blocks, tool_outputs


def extract_final_response(agent_response) -> str:
    if isinstance(agent_response, dict) and "messages" in agent_response:
        for msg in reversed(agent_response["messages"]):
            if hasattr(msg, "content") and msg.__class__.__name__ == "AIMessage":
                return re.sub(
                    r"<think>.*?</think>", "", msg.content, flags=re.DOTALL
                ).strip()
    return str(agent_response)
