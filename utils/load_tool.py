from langchain_mcp_adapters.client import MultiServerMCPClient


def get_tools(tool_url: str):
    client = MultiServerMCPClient(
        {
            "web-search": {
                "url": tool_url,  # "http://127.0.0.1:8000/mcp/",
                "transport": "streamable_http",
            }
        }
    )
    return client.get_tools()
