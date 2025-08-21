import openai
import asyncio


class DummyLLM:
    async def summarize(self, title, abstract):
        await asyncio.sleep(0.1)
        return f"(Stub) Summary of {title[:50]}..."


class OpenAILLM:
    def __init__(self, api_key, model="gpt-4o-mini"):
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model

    async def summarize(self, title, abstract):
        prompt = f"""
        You are a research assistant. Summarize the following ML paper in 2-3 sentences,
        focusing on the main contribution and novelty.

        Title: {title}

        Abstract: {abstract}
        """
        # Run in threadpool since SDK is blocking
        def _call():
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150,
            )
            return resp.choices[0].message.content.strip()

        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, _call)
