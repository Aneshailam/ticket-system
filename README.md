# Customer Support Ticket Management System

A small REST API that lets a support team create, view, update, search and report on customer support tickets. Tickets are stored in a local SQLite database, so they survive restarts.

## Tech stack and why
| Tool | Use |
|---|---|
| Python 3.10+ | Application logic |
| FastAPI | REST API and automatic interactive docs at `/docs` |
| SQLite (`sqlite3` from the standard library) | Local persistent storage, no server needed |
| Pydantic v2 (`pydantic[email]`) | Validates input (required fields, email format, allowed values) |
| pytest + httpx | Automated tests |
| Git | Version control |

I used Python's built-in `sqlite3` module and wrote the SQL myself, to keep the code simple. The SQL uses `?` placeholders so user input is never joined directly into a query.

## Project structure
```
ticket-system/
├── app/
│   ├── main.py        # FastAPI app and routes
│   ├── database.py    # SQLite connection and table creation
│   ├── models.py      # Pydantic schemas and enums
│   └── crud.py        # Database operations
├── tests/test_api.py  # Automated tests
├── tests_evidence/    # Saved API responses (evidence.md)
├── run_demo.sh        # Script that generated the evidence
├── tickets.db         # Sample database with 3 example tickets
├── requirements.txt
├── README.md
└── COMPLETION_NOTE.md
```

## Prerequisites
- Python 3.10 or newer
- Git (optional, for version control)

## Installation
```bash
git clone <your-repo-url>
cd ticket-system
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```bash
uvicorn app.main:app --reload
```
- API: http://127.0.0.1:8000
- Interactive docs (Swagger UI): http://127.0.0.1:8000/docs

The database file `tickets.db` is created automatically when the app starts. A sample `tickets.db` with example tickets is included. To start fresh, delete it and restart the app.

## API endpoints
| Method | Endpoint | Purpose | Success code |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/tickets` | Create a ticket (status starts as Open) | 201 |
| GET | `/tickets` | List tickets. Optional query params: `status`, `priority`, `email`, `ticket_id` | 200 |
| GET | `/tickets/{ticket_id}` | Get one ticket | 200 |
| PATCH | `/tickets/{ticket_id}` | Update `status` and/or `priority` | 200 |
| GET | `/reports/summary` | Total, Open, In Progress, Resolved and High-priority counts | 200 |

**Create example** `POST /tickets`
```json
{
  "customer_name": "Anita Kumar",
  "email": "anita@example.com",
  "subject": "Unable to log in",
  "description": "Password reset link is not working.",
  "priority": "High"
}
```

**Update example** `PATCH /tickets/TCK-1001`
```json
{ "status": "In Progress", "priority": "Medium" }
```

**Filter / search examples**
```
GET /tickets?status=Open
GET /tickets?priority=High
GET /tickets?status=Open&priority=High
GET /tickets?email=anita@example.com
GET /tickets?ticket_id=TCK-1001
```

## Validation and error handling
| Case | Response |
|---|---|
| Missing required field, bad email, blank text | 422 with details of the failing field |
| Priority not Low/Medium/High, or status not Open/In Progress/Resolved | 422 |
| PATCH with no fields | 422 |
| Ticket ID does not exist | 404 `Ticket 'TCK-9999' not found` |

## Testing
**Automated tests** (use a temporary database, your real data is not touched):
```bash
pytest -v
```

**Manual testing:** open `/docs`, click an endpoint, then "Try it out".

**Saved evidence:** the `tests_evidence` folder has screenshots of the API working in the `/docs` page: creating 3 tickets (High, Medium, Low), listing and getting one ticket, updating status and priority, filtering, the summary report, invalid inputs, and the tickets still being there after restarting the app. `evidence.md` has the same results as saved text.

## Design notes and assumptions
- Ticket IDs are `TCK-` plus 1000 plus the database row number, so the first ticket is `TCK-1001`.
- `created_at` is the server's local time in ISO format.
- Email search is case-insensitive. Ticket ID lookups are case-insensitive (`tck-1001` works).
- Only `status` and `priority` can be updated, as required. PATCH is used because updates are partial.
- Status can move between any values (for example Resolved back to Open), since the assignment does not restrict transitions.
