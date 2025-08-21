from fastapi import FastAPI
from sse_starlette.sse import EventSourceResponse
from .workflow import build_agent
import asyncio

app = FastAPI()
storage = None
agent = None

@app.on_event("startup")
async def startup_event():
    global storage, agent
    agent = await build_agent()
    storage = agent.storage

@app.get("/summaries")
async def get_summaries(limit: int = 20):
    return storage.list(limit)

@app.get("/stream")
async def stream():
    async def event_generator():
        async for record in agent.run_once():
            yield {"event": "summary", "data": record}
    return EventSourceResponse(event_generator())

def run():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
