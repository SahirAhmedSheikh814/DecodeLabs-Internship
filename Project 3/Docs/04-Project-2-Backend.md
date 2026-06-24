# 04 — Project 2: Backend API with FastAPI (Detailed)

> **Status: ⬜ To build.** This is the complete plan for Project 2. Project 2 = the
> Project 1 frontend **+** a Python/FastAPI backend that actually receives the form
> submissions.

---

## 🎯 Goal recap

Develop a simple backend API to handle application logic:
- API endpoints with **GET and POST**
- **Handle** user input + responses
- **Validate** basic data

**Stack:** Python + **FastAPI** + Uvicorn + Pydantic.

---

## 🧠 Key concept: what a "backend" is

The Project 1 site is **frontend only** (what the browser shows). A **backend** is a
separate program running on a server that:

1. **Listens** for requests (e.g. "here is a new contact message").
2. **Processes** them (validates: real email? name present?).
3. **Responds** ("OK, saved!" or "Error: bad email").
4. *(Project 3)* **Stores** the data permanently.

> Restaurant analogy: Frontend = dining room · Backend/API = kitchen · Database = pantry.

### ⚠️ Where does data go in Project 2 (no database yet)?

In Project 2 there is **no database**, so submissions are stored in a **Python list in
the server's memory (RAM)**. This means:

- ✅ You can POST data and immediately GET it back during the same run.
- ❌ When the server restarts, **the data is gone**.

That "data disappears on restart" problem is **exactly what Project 3 fixes** with
SQLite. So Project 2 being temporary is *by design*.

---

## 📂 Folder structure to create

Add a `backend/` folder next to the frontend files:

```
Project 2/
├── index.html          ┐
├── style.css           ├─ the SAME frontend, copied from Project 1
├── script.js           ┘   (you edit script.js to add fetch() calls)
├── assets/
├── Docs/               (copied forward)
├── README.md           (use Docs/README-Project-2.md)
└── backend/            ← NEW
    ├── main.py             FastAPI app + all endpoints
    ├── models.py           Pydantic validation models
    └── requirements.txt    dependencies
```

---

## 🔌 Endpoints to build

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/contact` | Receive contact form (name, email, message, contactType) + validate |
| `POST` | `/api/subscribe` | Receive newsletter email + validate |
| `GET`  | `/api/contacts` | Return all submitted contact messages (your "inbox") |
| `GET`  | `/api/subscribers` | Return all newsletter subscribers |
| `GET`  | `/api/health` | Simple "server is alive" check |

This satisfies the brief's **"GET / POST"** requirement.

---

## 🧩 Example code

### `models.py` — validation (Pydantic)

```python
from pydantic import BaseModel, EmailStr
from typing import Literal

class ContactMessage(BaseModel):
    name: str
    email: EmailStr                       # auto-rejects invalid emails (422)
    message: str = ""
    contactType: Literal["sayHi", "getQuote"] = "sayHi"

class Subscriber(BaseModel):
    email: EmailStr
```

### `main.py` — the API

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import ContactMessage, Subscriber

app = FastAPI(title="Positivus API")

# Allow the frontend (different origin) to call this API:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # for dev; restrict in production
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (Project 2 only — replaced by SQLite in Project 3)
contacts: list[dict] = []
subscribers: list[dict] = []

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.post("/api/contact")
def add_contact(data: ContactMessage):
    contacts.append(data.model_dump())
    return {"status": "success", "message": "Thanks, we got your message!"}

@app.get("/api/contacts")
def get_contacts():
    return contacts

@app.post("/api/subscribe")
def subscribe(data: Subscriber):
    subscribers.append(data.model_dump())
    return {"status": "success", "message": "Subscribed!"}

@app.get("/api/subscribers")
def get_subscribers():
    return subscribers
```

### `requirements.txt`

```
fastapi
uvicorn[standard]
pydantic[email]
```

---

## 🌉 Wiring the frontend (`script.js`) with `fetch()`

Replace the **fake** success block in the contact form handler with a real call:

```js
const res = await fetch("http://127.0.0.1:8000/api/contact", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    name: nameInput.value,
    email: emailInput.value,
    message: messageInput.value,
    contactType: document.querySelector('input[name="contactType"]:checked').value
  })
});
const result = await res.json();
if (res.ok) {
  submitBtn.textContent = "Message Sent! ✓";   // now it's TRUE
} else {
  submitBtn.textContent = "Please check your details";
}
```

Do the same for the newsletter form → `POST /api/subscribe`.

> 💡 Tip: put the base URL in one constant (e.g. `const API = "http://127.0.0.1:8000"`)
> so it's easy to swap for the deployed URL later.

---

## ▶️ Run & test

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

- API root: `http://127.0.0.1:8000`
- **Interactive docs (your free test page / admin panel):** `http://127.0.0.1:8000/docs`
  - Use it to POST test data and GET it back — great for your demo screenshots/video.

---

## ✅ Project 2 acceptance checklist

- [x] `backend/` created with `main.py`, `models.py`, `requirements.txt`
- [x] POST `/api/contact` + POST `/api/subscribe` working
- [x] GET `/api/contacts` + GET `/api/subscribers` + GET `/api/health` working
- [x] Pydantic validation rejects bad emails (422)
- [x] CORS enabled so the frontend can call the API
- [x] `script.js` forms wired with real `fetch()` (no more fake success)
- [x] Tested via `/docs` and via the actual website forms

---

*Next: `05-Project-3-Database.md`*
