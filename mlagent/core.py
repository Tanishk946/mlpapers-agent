import asyncio

class Agent:
    def __init__(self, tools, llm, storage):
        self.tools = tools
        self.llm = llm
        self.storage = storage

    async def run_once(self):
        # 1. Fetch new papers
        papers = []
        for tool in self.tools:
            new = await tool.fetch()
            papers.extend(new)

        # 2. Summarize
        for paper in papers:
            summary = await self.llm.summarize(paper["title"], paper["summary"])
            record = {
                "id": paper["id"],
                "title": paper["title"],
                "summary": summary,
                "link": paper["link"]
            }
            self.storage.save(record)
            yield record
