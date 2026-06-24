"""
Positivus API — Project 3 (Database Integration)
=================================================

A FastAPI backend for the Positivus landing page that now stores every form
submission in a **SQLite database** (``positivus.db``), so the data survives a
server restart and supports full **CRUD**:

  * Contact form    -> POST   /api/contact         (Create)
                       GET    /api/contacts         (Read)
                       PUT    /api/contacts/{id}    (Update)
                       DELETE /api/contacts/{id}    (Delete)

  * Newsletter form -> POST   /api/subscribe        (Create)
                       GET    /api/subscribers      (Read)
                       DELETE /api/subscribers/{id} (Delete)

Validation still happens automatically via the Pydantic models in
``models.py`` (e.g. a malformed email is rejected with HTTP 422 before our
code runs).

Run it:
    cd backend
    pip install -r requirements.txt
    uvicorn main:app --reload

Then open the auto-generated, interactive docs (your admin panel):
    http://127.0.0.1:8000/docs
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

import crud
import database
from models import ContactMessage, Subscriber


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create the database tables once, when the server starts up."""
    database.init_db()
    yield


app = FastAPI(
    title="Positivus API",
    description="Backend + SQLite database for the Positivus landing page "
    "(DecodeLabs Internship — Project 3).",
    version="3.0.0",
    lifespan=lifespan,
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
# Health / info
# ----------------------------------------------------------------------------
@app.get("/")
def root():
    """Tiny landing endpoint so visiting the API root isn't a 404."""
    return {
        "name": "Positivus API",
        "status": "ok",
        "storage": "SQLite (positivus.db)",
        "docs": "/docs",
        "endpoints": [
            "POST   /api/contact",
            "GET    /api/contacts",
            "PUT    /api/contacts/{id}",
            "DELETE /api/contacts/{id}",
            "POST   /api/subscribe",
            "GET    /api/subscribers",
            "DELETE /api/subscribers/{id}",
            "GET    /api/health",
        ],
    }


@app.get("/api/health")
def health():
    """Simple 'server is alive' check that also reports row counts."""
    return {
        "status": "ok",
        "contacts": len(crud.get_contacts()),
        "subscribers": len(crud.get_subscribers()),
    }


# ----------------------------------------------------------------------------
# Contact form — full CRUD
# ----------------------------------------------------------------------------
@app.post("/api/contact")
def add_contact(data: ContactMessage):
    """CREATE: validate a contact submission and save it to the database."""
    new_id = crud.create_contact(data.name, data.email, data.message, data.contactType)
    return {"status": "success", "message": "Thanks, we got your message!", "id": new_id}


@app.get("/api/contacts")
def list_contacts():
    """READ: return every contact submission (newest first)."""
    return crud.get_contacts()


@app.put("/api/contacts/{contact_id}")
def edit_contact(contact_id: int, data: ContactMessage):
    """UPDATE: overwrite an existing contact. 404 if the id doesn't exist."""
    changed = crud.update_contact(
        contact_id, data.name, data.email, data.message, data.contactType
    )
    if not changed:
        raise HTTPException(status_code=404, detail=f"Contact {contact_id} not found")
    return {"status": "updated", "id": contact_id}


@app.delete("/api/contacts/{contact_id}")
def remove_contact(contact_id: int):
    """DELETE: remove a contact by id. 404 if the id doesn't exist."""
    deleted = crud.delete_contact(contact_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Contact {contact_id} not found")
    return {"status": "deleted", "id": contact_id}


# ----------------------------------------------------------------------------
# Newsletter form — Create, Read, Delete
# ----------------------------------------------------------------------------
@app.post("/api/subscribe")
def subscribe(data: Subscriber):
    """CREATE: validate a newsletter email and save it (duplicates ignored)."""
    email = data.email.lower()
    new_id = crud.create_subscriber(email)
    if new_id is None:
        return {"status": "success", "message": "You're already subscribed!"}
    return {"status": "success", "message": "Subscribed!", "id": new_id}


@app.get("/api/subscribers")
def list_subscribers():
    """READ: return every newsletter subscriber (newest first)."""
    return crud.get_subscribers()


@app.delete("/api/subscribers/{subscriber_id}")
def remove_subscriber(subscriber_id: int):
    """DELETE: remove a subscriber by id. 404 if the id doesn't exist."""
    deleted = crud.delete_subscriber(subscriber_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Subscriber {subscriber_id} not found")
    return {"status": "deleted", "id": subscriber_id}
