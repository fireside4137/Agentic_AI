# Agentic AI (Agno Agents & Streamlit UI)

A collection of AI agents and multi-agent workflows built with [Agno](https://github.com/agno-agi/agno), Groq models, and Streamlit.

## Project Structure

- `youtube_analyzer.py` — YouTube content & timestamp analyzer using `YouTubeTools`.
- `ui.py` — Streamlit web interface for the YouTube Video Analyzer.
- `finance.py` — Investment analyst agent using `YFinanceTools`, `WebSearchTools`, and `DuckDuckGoTools`.
- `memory.py` — Stateful agent with persistent SQLite memory (`SqliteDb`).
- `team.py` — Multi-agent `Team` ("Answer & Translation Team") coordinating English, Chinese, and Hindi agents.
- `agent.py` — Music producer/composer agent using `WebSearchTools`, `FirecrawlTools`, and `ElevenLabsTools`.
- `Dockerfile` — Containerizes the Streamlit YouTube Video Analyzer (`ui.py`).

## Prerequisites

- Python 3.14+ (or Docker)
- API keys for the services you plan to use (Groq is required; Google, Firecrawl, and ElevenLabs are used by specific scripts).

## Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/fireside4137/Agentic_AI.git
   cd Agentic_AI
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   Fill in your API keys in `.env`:
   - `GROQ_API_KEY` — Required for Groq-backed agents
   - `GOOGLE_API_KEY` — Optional (for Gemini models)
   - `FIRECRAWL_API_KEY` — Required for `FirecrawlTools` in `agent.py`
   - `ELEVEN_LABS_API_KEY` — Required for `ElevenLabsTools` in `agent.py`

## Usage

### Streamlit UI (YouTube Video Analyzer)
```bash
streamlit run ui.py
```

### CLI Agents
```bash
python finance.py
python memory.py
python team.py
python agent.py
```

## Docker

Build and run the Streamlit UI container:
```bash
docker build -t agno-agents .
docker run -p 8501:8501 --env-file .env agno-agents
```
Then open `http://localhost:8501`.
