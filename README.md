# ML Papers Agent

A lightweight agentic workflow that fetches recent **statistical machine learning articles from arXiv**, summarizes them with an LLM, and stores the results in SQLite.  
It also exposes a **FastAPI server** with SSE streaming for live updates.

## Features
- Agent core with tool execution loop
- ArXiv fetcher tool for categories (`stat.ML`, `cs.LG`)
- LLM summarizer (works with OpenAI API or local stub)
- SQLite storage
- FastAPI server with endpoints:
  - `/stream` (live SSE updates)
  - `/summaries` (stored summaries)

## Architecture
    ┌──────────────┐
    │   arXiv API  │   (stat.ML / cs.LG papers)
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │   Tool       │  (ArxivTool fetches metadata)
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │    Agent     │  (coordinates workflow)
    │ - runs tool  │
    │ - calls LLM  │
    │ - stores res │
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │    LLM       │  (Dummy or OpenAI)
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │  Storage     │  (SQLite: papers.db)
    └──────┬───────┘
           │
           ▼
    ┌──────────────┐
    │   API Server │  (FastAPI)
    │ /summaries   │
    │ /stream      │
    └──────────────┘

**Flow:**  
1. The **ArxivTool** fetches recent papers.  
2. The **Agent** passes abstracts to the **LLM**.  
3. The **LLM** returns a summary.  
4. The summary is stored in **SQLite**.  
5. Results are exposed via a **FastAPI server** (REST + SSE).  

---

## File Breakdown & Importance

- **`core.py`** → coordinates the workflow (fetch → summarize → store).  
- **`tools.py`** → isolates data-fetching logic (currently arXiv).  
- **`llm.py`** → abstracts LLM provider, so you can swap between Dummy (offline testing) and OpenAI (real reasoning).  
- **`storage.py`** → persistence in SQLite (so results survive restarts).  
- **`workflow.py`** → builder: decides which LLM to use based on environment variables.  
- **`server.py`** → serves results via API (so agent can integrate with dashboards or other services).  
- **`scripts/run_ml_watch.py`** → quick developer utility to run the agent once.  

## Installation
```bash
git clone <your-repo-url>
cd mlpapers-agent
python -m venv .venv && source .venv/bin/activate
pip install -e .

## Running the Agent

### Option 1: Dummy Mode (no API key needed)

Runs with fake summaries. Great for testing without any setup.

export MLPAPERS_LLM_PROVIDER=dummy
python scripts/run_ml_watch.py

### Option 2: OpenAI Mode (API key needed)
export MLPAPERS_LLM_PROVIDER=openai
export MLPAPERS_OPENAI_API_KEY=sk-your-key-here
export MLPAPERS_OPENAI_MODEL=gpt-4o-mini   # or gpt-4, gpt-3.5-turbo, etc.
python scripts/run_ml_watch.py
```
---

## Why is this project important?

- Demonstrates how to build **agentic workflows** in practice:  
  tools → reasoning → persistence → serving results.  
- Shows **modular design** — easy to swap out LLM providers or data sources.  
- Implements **real-time streaming** with FastAPI’s Server-Sent Events (SSE).  
- Uses **SQLite for persistence**, making the system reliable across runs.  
- Provides a **minimal, beginner-friendly blueprint** for real-world AI infrastructure projects.  

This small project mirrors the same design principles used in production-scale AI assistants, data pipelines, and research tools.

## Next Steps (Extensions)

- Add **continuous polling** (fetch new papers every N minutes).  
- Add a **frontend dashboard** to visualize new summaries live.  
- Support more **LLM providers** (Anthropic, Ollama, HuggingFace models).  
- Replace SQLite with **Postgres or ElasticSearch** for scalability and search.  
- Extend to other domains (e.g., NLP, computer vision, reinforcement learning).  
- Add collaborative features (e.g., team annotations or paper ranking).  
