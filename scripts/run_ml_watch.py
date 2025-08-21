import asyncio
from mlagent.workflow import build_agent

async def main():
    agent = await build_agent()
    async for record in agent.run_once():
        print(f"[NEW] {record['title']} -> {record['summary']}")

if __name__ == "__main__":
    asyncio.run(main())
