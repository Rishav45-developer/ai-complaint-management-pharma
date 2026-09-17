# Pharma Customer Complaint Management System — Backend Documentation

AI-powered customer complaint intake and triage system for a pharmaceutical
API/FDF manufacturer. Built with FastAPI, PostgreSQL, and a LangGraph agent
running on Groq.

This document explains what every file does, in plain language, and how a
request flows through the system end to end.

---

## Project structure

```
backend/
├── requirements.txt
├── .env.example
├── .env                    (you create this, never commit it)
└── app/
    ├── main.py
    ├── core/
    │   ├── config.py
    │   └── numbering.py
    ├── db/
    │   └── database.py
    ├── models/
    │   ├── enums.py
    │   ├── user.py
    │   ├── product.py
    │   ├── complaint.py
    │   ├── investigation.py
    │   └── audit.py
    ├── schemas/
    │   ├── product.py
    │   ├── complaint.py
    │   └── investigation.py
    ├── agents/
    │   ├── state.py
    │   ├── llm.py
    │   ├── nodes.py
    │   └── graph.py
    └── routers/
        ├── products.py
        ├── complaints.py
        └── ai_copilot.py
```

---

## `app/core/` — settings & small helpers

**`config.py`** — Reads all secrets/settings (DB link, Groq API key, JWT
secret) from the `.env` file into one `Settings` object. Every other file
that needs a setting imports from here instead of calling `os.getenv()`
directly, so there's one place to change how settings are loaded.

**`numbering.py`** — Generates complaint numbers like `CMP-2026-000001`.
Counts how many complaints already exist this year and picks the next
number in sequence.

---

## `app/db/` — database connection

**`database.py`** — Sets up the connection to Postgres (the "engine") and
creates `SessionLocal`, a factory for database sessions. Also defines
`Base`, which every table model inherits from, and `get_db()`, a helper
FastAPI uses to open a fresh DB connection per request and always close it
afterward, even if the request crashes.

---

## `app/models/` — the database tables (SQLAlchemy)

Each file here maps to one or more actual tables in Postgres.

**`enums.py`** — Fixed lists of allowed values, not a table itself. E.g.
`Severity` can only be `critical` / `major` / `minor`, `ComplaintStatus`
can only be one of 8 specific stages. Keeps invalid values out of the
database.

**`user.py`** — The `users` table: who can log into the system (admin, QA
manager, investigator, CSR) and their login credentials.

**`product.py`** — Two tables: `products` (the drug itself — name, API vs
FDF, dosage form) and `batches` (a specific manufactured lot of that
product, with expiry date). A complaint always points to a product, and
usually to a specific batch too, because pharma complaints need to trace
back to exactly which lot was defective.

**`complaint.py`** — The `complaints` table, the core of the system.
Stores who complained, which product/batch, the raw description, and the
fields the AI fills in later: `category`, `severity`, `ai_confidence`,
`ai_summary`.

**`investigation.py`** — Two tables: `investigations` (root-cause
investigation opened for a complaint) and `capas` (Corrective/Preventive
Actions taken as a result). This is the workflow stage after triage — the
tables exist but API endpoints for this aren't built yet.

**`audit.py`** — Two tables: `audit_logs` (a permanent record of every
status change — who changed what, when — required for pharma regulatory
traceability) and `agent_runs` (a log of every AI analysis run, so you can
show what the AI said and why).

---

## `app/schemas/` — API input/output shapes (Pydantic)

Not database tables — these define what JSON goes in and out of the API,
and FastAPI uses them to validate requests automatically before your code
runs.

**`product.py`** — Shapes for creating/returning products and batches.

**`complaint.py`** — The important one:
- `ComplaintCreate` — what the "Log Customer Complaint" form sends on submit
- `ComplaintOut` — what a complaint looks like when returned to the frontend
- `AiCopilotAnalyzeRequest` — what the frontend sends when the user clicks
  "Analyze with AI" (raw complaint text + optional product/batch)
- `AiCopilotAnalyzeResponse` — what the AI Copilot returns: suggested
  category, severity, confidence, summary, completeness score, duplicate
  matches. This is the exact shape the Risk Assessment panel displays.

**`investigation.py`** — Shapes for investigation/CAPA data (not wired to
endpoints yet).

---

## `app/agents/` — the LangGraph AI pipeline

**`state.py`** — The "clipboard" passed between AI steps. Starts with just
`raw_text`; each step writes its findings onto it (category, severity,
summary, etc.) as it passes through.

**`llm.py`** — Sets up the connection to Groq's models.
`get_triage_llm()` = fast/cheap model for straightforward classification
(`openai/gpt-oss-20b`). `get_reasoning_llm()` = bigger model for harder
comparisons like duplicate detection (`openai/gpt-oss-120b`). Also has
`extract_json()`, which pulls a clean JSON object out of the model's text
response even if it wrapped the JSON in extra commentary.

**`nodes.py`** — The 4 thinking steps, each a separate function:
1. `classify_node` — decides category + severity + whether it's a
   potential adverse event
2. `completeness_node` — checks whether the complaint text has enough
   detail (batch number, date, etc.) and flags what's missing
3. `summarize_node` — writes a short 1-2 sentence summary
4. `duplicate_check_node` — compares this complaint against recent ones to
   spot likely repeats

**`graph.py`** — Wires the 4 steps together in order:
`classify → completeness → duplicate_check → summarize`, and exposes one
function, `run_risk_assessment()`, that runs the full pipeline and
returns the combined result.

---

## `app/routers/` — the API endpoints

**`products.py`**
- `POST /products` — create a product
- `GET /products` — list products
- `GET /products/{id}` — get one product
- `POST /products/{id}/batches` — create a batch
- `GET /products/{id}/batches` — list batches for a product

**`complaints.py`**
- `POST /complaints` — final form submit; also writes an `AuditLog` entry
- `GET /complaints` — list complaints, optional `?status=` filter
- `GET /complaints/{id}` — get one complaint
- `PATCH /complaints/{id}/status` — move a complaint through the workflow;
  also writes an `AuditLog` entry

**`ai_copilot.py`**
- `POST /ai-copilot/analyze` — the endpoint the frontend calls when the
  user clicks "Analyze with AI". It:
  1. looks up the product/batch to give the AI context
  2. pulls recent complaints for duplicate-checking
  3. runs `run_risk_assessment()`
  4. logs the run to `AgentRun`
  5. returns the result shaped for the Risk Assessment panel

---

## `app/main.py`

Creates the FastAPI app, enables CORS (so the React frontend on a
different port can call this API), registers all three routers above, and
creates the database tables on startup if they don't already exist.

---

## Request flow, start to finish

```
User pastes complaint text in frontend
        │
        ▼
POST /ai-copilot/analyze          (routers/ai_copilot.py)
        │
        ▼
run_risk_assessment()             (agents/graph.py)
        │
        ▼
classify → completeness → duplicate_check → summarize
        (agents/nodes.py, each step calling agents/llm.py)
        │
        ▼
Result shaped by AiCopilotAnalyzeResponse   (schemas/complaint.py)
        │
        ▼
Frontend pre-fills "Log Customer Complaint" form + shows Risk Assessment panel
        │
        ▼
User reviews/edits, clicks Submit
        │
        ▼
POST /complaints                  (routers/complaints.py)
        → saves to complaints table, writes AuditLog entry
```

---

## Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then fill in real values
```

Required in `.env`:
- `DATABASE_URL` — your Postgres connection string
- `GROQ_API_KEY` — from https://console.groq.com

Make sure Postgres is running and the database in `DATABASE_URL` exists,
then:

```bash
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/docs` for interactive API docs (Swagger UI).

---

## Known gaps / not yet built

- No authentication wired to routes yet (User model + JWT settings exist,
  login/signup endpoints don't)
- Investigation/CAPA endpoints not built (models exist)
- No root-cause-suggestion or CAPA-recommendation AI agent yet
- Frontend (React + Redux) not started