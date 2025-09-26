from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


# def llm(model_name, base_url, temprature, max_tokens, api_key="not-needed"):
#     llm = ChatOpenAI(
#         model= model_name, #"atx-labs/atx-qwen3",
#         openai_api_base= base_url, #"https://suraj2794s--atx-qwen3-vllm-serve.modal.run/v1",
#         openai_api_key=api_key,   # empty since your server doesn’t require a key
#         temperature=temprature,
#         max_tokens=max_tokens,
#     )

#     return llm


from langchain_openai import ChatOpenAI


def get_llm(
    model_name: str,
    temperature: float = 0.7,
    max_tokens: int = 512,
    api_key: str | None = None,
    base_url: str | None = None,
):

    params = {
        "model": model_name,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    # Only add base_url if provided (for OSS endpoints)
    if base_url:
        params["openai_api_base"] = base_url

    # Only add key if provided (else falls back to env var for official OpenAI)
    if api_key:
        params["openai_api_key"] = api_key

    return ChatOpenAI(**params)
