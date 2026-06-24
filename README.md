# Smart Document Intelligence API

A document analysis API with a multi-agent parallel architecture. Upload a contract, invoice, or CV and get a structured intelligence report in seconds — powered by three AI agents running simultaneously across multiple LLM providers.

---

## Architecture

```
Document (PDF / DOCX)
        │
        ▼
┌───────────────────────┐
│   Orchestrator Agent  │  OpenAI · gpt-4o-mini
│  Detects document type│
│  Activates agents     │
└──────────┬────────────┘
           │
     ┌─────┼─────┐
     ▼     ▼     ▼
 Extractor  Risk    Action
  Agent   Analyzer Evaluator
Anthropic  OpenAI   OpenAI
     │     │     │
     └─────┼─────┘
           ▼
   Final Report (Structured Output)
```

The three agents run in parallel via `asyncio.gather()` — no sequential bottlenecks.

---

## Stack

| Layer | Technology |
|---|---|
| API | FastAPI |
| Structured Outputs | Instructor + Pydantic |
| LLM Providers | OpenAI, Anthropic |
| Local inference | Ollama (local dev only) |
| Document parsing | PyPDF2, python-docx |
| Async | asyncio |
| Frontend | HTML, CSS, Vanilla JS |

---

## Supported Document Types

| Type | Extracted fields |
|---|---|
| **Contract** | Parties, dates, value, obligations |
| **Invoice** | Vendor, client, items, total, tax |
| **CV / Resume** | Skills, experience, education, languages |

---

## Installation

```bash
git clone https://github.com/yourusername/document-intelligence
cd document-intelligence
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Environment variables

```bash
cp .env.example .env
```

```env
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
```

### Run

```bash
uvicorn main:app --reload
```

Open `http://localhost:8000` to access the UI or `http://localhost:8000/docs` for the Swagger interface.

---

## Endpoints

### `POST /api/analyze`

Upload a PDF or DOCX file and receive a full intelligence report.

**Request:** `multipart/form-data` with a `file` field.

**Response:**
```json
{
  "document_id": "uuid",
  "processed_at": "2026-06-23T18:45:26",
  "processing_time_seconds": 10.93,
  "document": { "file_name": "...", "file_type": "pdf", "char_count": 8336 },
  "orchestrator": { "document_type": "contract", "language": "Spanish", "estimated_complexity": 6 },
  "extracted_data": { "parties": ["..."], "start_date": "...", "key_obligations": ["..."] },
  "risk_analysis": { "risk_level": "medium", "score": 6, "missing_clauses": ["..."] },
  "action_plan": { "recommended_action": "review", "estimated_review_time_hours": 2 }
}
```

### `GET /health`

```json
{ "status": "ok" }
```

### `GET /docs`

Interactive Swagger UI with all endpoints.

---

## Project Structure

```
document-intelligence/
├── main.py
├── .env
├── .env.example
├── requirements.txt
├── static/
│   ├── index.html
│   └── styles.css
└── app/
    ├── routers/
    │   └── documents.py
    ├── services/
    │   ├── document_parser.py
    │   ├── orchestrator.py
    │   ├── extractor_anthropic.py
    │   ├── risk_analyzer.py
    │   └── action_evaluator_openai.py
    └── models/
        └── schemas.py
```

---

## Key Technical Decisions

**Multi-provider by design** — each agent uses a different LLM provider. This demonstrates provider abstraction and makes the system resilient to individual provider outages.

**Parallel execution** — `asyncio.gather()` runs the three agents simultaneously. On a real contract (~8k chars), total processing time is ~11 seconds instead of ~30 seconds sequential.

**Structured outputs with Instructor** — every agent returns a validated Pydantic model. No JSON parsing, no hallucinated fields, automatic retries on validation failure.

**Dynamic schema routing** — the extractor selects the appropriate Pydantic schema (`ContractData`, `InvoiceData`, `CVData`) based on the orchestrator's classification. Adding a new document type requires only a new schema and one line in the schema map.

---

## Local Development with Ollama

For privacy-sensitive documents, the risk analyzer can run locally via Ollama:

```bash
ollama pull llama3.1
```

Update `risk_analyzer.py` to point to `http://localhost:11434/v1`.

---

## Roadmap

- [ ] Add `ReportData` schema for business reports
- [ ] Session history — reanalyze and compare document versions
- [ ] Confidence scores per agent
- [ ] Export report as PDF