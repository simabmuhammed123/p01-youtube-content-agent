# P01 — YouTube Content Creation Agent

An AI agent that researches any topic on the web, then writes a complete, structured YouTube script with hooks, timestamps, and CTAs — in seconds.

## Architecture

```
User (Streamlit UI)
       ↓
LangChain ReAct Agent (orchestrates everything)
       ↓
┌─────────────────────────────────┐
│  Tool 1: Web Search             │  ← Serper / Tavily API
│  Tool 2: Script Writer          │  ← LLM (Gemini / GPT-4o)
│  Tool 3: Title Generator        │  ← LLM (Gemini / GPT-4o)
└─────────────────────────────────┘
       ↓
Formatted Script + Title Ideas (downloadable)
```

## Setup (5 minutes)

### 1. Clone and install

```bash
git clone <your-repo>
cd p01_youtube_agent
pip install -r requirements.txt
```

### 2. Get API keys

| Key | Where | Free Tier |
|-----|-------|-----------|
| `GOOGLE_API_KEY` | [aistudio.google.com](https://aistudio.google.com) | Yes |
| `SERPER_API_KEY` | [serper.dev](https://serper.dev) | 2500 free searches |
| `OPENAI_API_KEY` | [platform.openai.com](https://platform.openai.com) | Pay-as-you-go |
| `TAVILY_API_KEY` | [app.tavily.com](https://app.tavily.com) | 1000 free/month |

> **Recommended combo:** GOOGLE_API_KEY + SERPER_API_KEY (both have free tiers)

### 3. Configure .env

```bash
cp .env.example .env
# Edit .env and add your keys
```

### 4. Run

```bash
streamlit run app.py
```

Open: http://localhost:8501

---

## Project Structure

```
p01_youtube_agent/
├── app.py               # Streamlit UI (run this)
├── src/
│   └── agent.py         # LangChain agent, tools, prompts
├── requirements.txt     # Dependencies
├── .env.example         # API key template
└── README.md
```

## Features

- Real-time web search before writing (no hallucinations)
- Structured script: Hook → Intro → Main Content → CTA → Outro
- Timestamps auto-generated [00:00], [01:30], etc.
- 5 high-CTR title ideas + thumbnail text
- Tone selector: Educational / Entertaining / Storytelling / Motivational / Documentary
- Length selector: 3-5 min / 8-10 min / 15-20 min
- Download as .txt or .md
- Agent reasoning steps visible in UI
- Refine/iterate on existing script without re-searching
- Session history tracking

## Customisation

**Change the LLM model** — in `src/agent.py`, `get_llm()`:
```python
model="gemini-1.5-pro"   # more capable, slower
model="gemini-1.5-flash" # faster, cheaper (default)
```

**Add more tools** — the agent is modular. Add any Tool to the `tools` list in `build_agent()`.

**Change script format** — edit `SCRIPT_PROMPT` in `src/agent.py` to change sections, add/remove timestamps, change language, etc.

## Cost Estimate

| Provider | Cost per script |
|----------|----------------|
| Gemini Flash + Serper | ~$0.002 |
| GPT-4o-mini + Serper | ~$0.005 |
| GPT-4o + Tavily | ~$0.04 |

## Next Steps (Wave 1 → Portfolio)

1. Add YouTube Analytics API to study top-performing videos before writing
2. Add SEO keyword density checker
3. Add multi-language support
4. Deploy to AWS EC2 with Docker
