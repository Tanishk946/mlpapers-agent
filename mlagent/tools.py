import feedparser
import asyncio

class ArxivTool:
    def __init__(self, categories=["stat.ML", "cs.LG"], limit=5):
        self.categories = categories
        self.limit = limit

    async def fetch(self):
        papers = []
        for cat in self.categories:
            url = f"http://export.arxiv.org/rss/{cat}"
            feed = feedparser.parse(url)
            for entry in feed.entries[:self.limit]:
                papers.append({
                    "id": entry.id,
                    "title": entry.title,
                    "summary": entry.summary,
                    "link": entry.link
                })
            await asyncio.sleep(1)  # be kind to arXiv
        return papers
