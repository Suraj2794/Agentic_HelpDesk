from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class ChatRequest(BaseModel):
    user_query: str


class ToolCall(BaseModel):
    name: str
    args: Dict[str, Any]
    id: str
    type: str


class ToolOutput(BaseModel):
    tool_name: str
    content: Any
    tool_call_id: Optional[str]


class ReasoningBlock(BaseModel):
    content: str


class ChatResponse(BaseModel):
    decision: str
    reasoning: str
    tool_calls: List[ToolCall]
    tool_outputs: List[ToolOutput]
    reasoning_blocks: List[ReasoningBlock]
    final_response: str


class SearchDecision(BaseModel):
    web_search: bool = Field(
        ...,
        description="Whether the query requires a real-time web search to answer (true/false).",
    )
    reasoning: str = Field(
        ..., description="Explanation of whether web search is needed."
    )
