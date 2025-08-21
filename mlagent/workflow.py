import os
from .core import Agent
from .tools import ArxivTool
from .storage import Storage
from .llm import DummyLLM, OpenAILLM


async def build_agent():
    tool = ArxivTool()
    storage = Storage("papers.db")

    provider = os.getenv("MLPAPERS_LLM_PROVIDER", "dummy").lower()

    if provider == "openai":
        api_key = os.getenv("MLPAPERS_OPENAI_API_KEY")
        model = os.getenv("MLPAPERS_OPENAI_MODEL", "gpt-4o-mini")
        llm = OpenAILLM(api_key, model)
    else:
        llm = DummyLLM()

    agent = Agent([tool], llm, storage)
    return agent
