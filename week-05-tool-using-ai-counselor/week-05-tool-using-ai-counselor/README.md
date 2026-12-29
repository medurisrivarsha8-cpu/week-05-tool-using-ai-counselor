# Week 05 – Tool-Using AI Counselor

## Project idea
A small fictional campus counselor that answers questions about course duration and prerequisites. It uses exactly two read-only tools and a validated allowlist dispatcher. It does not edit the catalog or access external student data.

## Files
- `catalog.py` – six fictional course records.
- `tools.py` – two read-only tools.
- `dispatcher.py` – allowlist and argument validation.
- `pipeline.py` – three-step plain Python pipeline and equivalent LangChain pipeline.
- `agent.py` – bounded agent with a maximum of two tool calls and a fallback.
- `main.py` – terminal chat interface.
- `tests.py` – acceptance checks and `evaluation.csv` generator.

## Setup (Windows / VS Code terminal)
1. Open this folder in VS Code.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `.venv\Scripts\activate`
4. Install dependency: `pip install -r requirements.txt`
5. Run tests: `python tests.py`
6. Start chatbot: `python main.py`

## LangChain comparison
Both pipelines perform the same three steps:
1. Normalize the question (`str` → `dict`).
2. Choose an allowed tool (`dict` → `dict`).
3. Execute and format the result (`dict` → `str`).

Run the framework version from a Python prompt:
`from pipeline import run_langchain_pipeline`
`run_langchain_pipeline("What is Python duration?")`

## Architecture and types
`Student question (str) → normalize (dict) → choose tool (dict) → validated dispatcher (dict) → read-only catalog tool (dict) → formatted answer (str)`

## Prompt/parser and workflow edge cases
- A question containing `{student_name}` is handled as ordinary text; braces are not interpolated.
- A missing `duration` field is detected in a sample parsed record and is never invented.
- An empty first-stage output leads to a safe counselor fallback.
- Unknown actions and unexpected/missing arguments are rejected.
- The agent makes at most two tool calls.

## Key observations
- A fixed allowlist limits the counselor to two read-only actions.
- Argument validation prevents accidental extra parameters.
- Unknown or empty questions receive a fallback instead of fabricated catalog information.

## Data note
All course records are fictional and are included locally in `catalog.py`.
