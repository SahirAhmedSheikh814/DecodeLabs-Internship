"""
Positivus API — Project 2 (Backend API Development)
===================================================

A small FastAPI backend that receives the two Positivus forms:

  * Contact form    -> POST /api/contact
  * Newsletter form -> POST /api/subscribe

It validates the input (via Pydantic models in ``models.py``), stores it in
memory (a plain Python list), and lets you read it back with GET endpoints.

⚠️  Project 2 has NO database yet. Submissions live in RAM and are lost when
    the server restarts — that is fixed in Project 3 with SQLite.

Run it:
    cd backend
    pip install -r requirements.txt
    uvicorn main:app --reload

Then open the auto-generated, interactive docs:
    http://127.0.0.1:8000/docs
"""

from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models import ContactMessage, Subscriber

app = FastAPI(
    title="Positivus API",
    description="Backend for the Positivus landing page (DecodeLabs Internship — Project 2).",
    version="1.0.0",
)

# ----------------------------------------------------------------------------
# CORS — let the frontend (served from a different origin/port) call this API.
# For local development we allow everything; tighten this in production.
# ----------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------------------------------------------------
# In-memory "storage" (Project 2 only — replaced by SQLite in Project 3).
# ----------------------------------------------------------------------------
contacts: list[dict] = []
subscribers: list[dict] = []


def _now() -> str:
    """Return the current UTC time as an ISO-8601 string."""
    return datetime.now(timezone.utc).isoformat()


# ----------------------------------------------------------------------------
# Health / info
# ----------------------------------------------------------------------------
@app.get("/")
def root():
    """Tiny landing endpoint so visiting the API root isn't a 404."""
    return {
        "name": "Positivus API",
        "status": "ok",
        "docs": "/docs",
        "endpoints": [
            "POST /api/contact",
            "POST /api/subscribe",
            "GET /api/contacts",
            "GET /api/subscribers",
            "GET /api/health",
        ],
    }


@app.get("/api/health")
def health():
    """Simple 'server is alive' check."""
    return {
        "status": "ok",
        "contacts": len(contacts),
        "subscribers": len(subscribers),
    }


# ----------------------------------------------------------------------------
# Contact form
# ----------------------------------------------------------------------------
@app.post("/api/contact")
def add_contact(data: ContactMessage):
    """Receive + validate a contact submission, then store it in memory."""
    record = data.model_dump()
    record["id"] = len(contacts) + 1
    record["created_at"] = _now()
    contacts.append(record)
    return {"status": "success", "message": "Thanks, we got your message!", "id": record["id"]}


@app.get("/api/contacts")
def get_contacts():
    """Return every contact submission received so far (newest first)."""
    return list(reversed(contacts))


# ----------------------------------------------------------------------------
# Newsletter form
# ----------------------------------------------------------------------------
@app.post("/api/subscribe")
def subscribe(data: Subscriber):
    """Receive + validate a newsletter email, then store it in memory."""
    email = data.email.lower()

    # Avoid obvious duplicates (nice-to-have; a real UNIQUE constraint arrives in P3).
    already = any(s["email"] == email for s in subscribers)
    if already:
        return {"status": "success", "message": "You're already subscribed!"}

    record = {"id": len(subscribers) + 1, "email": email, "created_at": _now()}
    subscribers.append(record)
    return {"status": "success", "message": "Subscribed!", "id": record["id"]}


@app.get("/api/subscribers")
def get_subscribers():
    """Return every newsletter subscriber (newest first)."""
    return list(reversed(subscribers))
