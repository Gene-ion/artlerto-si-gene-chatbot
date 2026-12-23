# ARTlerto si GENE
*When storms draw near, be ready, not in fear.*

Disaster-preparedness chatbot for Filipino households and students.

**SDG 11, Sustainable Cities and Communities** (target 11.5: reduce disaster losses).

## Setup and run
    python -m venv .venv
    .venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env          # macOS/Linux: cp
    python main.py                  # open http://127.0.0.1:8000

Environment: `GEMINI_API_KEY` (required), `GEMINI_MODEL`, `GEMINI_FALLBACK_MODELS` (optional).

## Workflow
```mermaid
flowchart LR
  U[User] --> D{Gemini decides<br>prompt + memory}
  D -->|tool call| T[Search or tool]
  T --> D
  D -->|answer| R[Reply]
```

## Features
- RAG: keyword search over `knowledge/preparedness.md` (team-written summaries, not official text).
- Tools: supplies calculator, go-bag checker, wind signal, rainfall warning.
- Memory: last 16 messages per browser session.

## Known limitations
No live weather or alerts. Keyword search can miss wording. Small knowledge base. Memory is lost on restart. Backup models share the same API key and quota limits may apply.
