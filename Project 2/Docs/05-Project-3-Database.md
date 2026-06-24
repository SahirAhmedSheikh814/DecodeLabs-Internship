# 05 — Project 3: Database Integration with SQLite (Detailed)

> **Status: ⬜ To build.** Project 3 = the Project 2 frontend+backend **+** a SQLite
> database so form submissions are stored permanently and can be managed with full
> CRUD.

---

## 🎯 Goal recap

Connect the backend to a database to **store and retrieve** data:
- Design a **simple schema**
- Perform **CRUD** (Create, Read, Update, Delete)
- Ensure **proper data handling**

**Stack:** **SQLite** — built into Python (`sqlite3`), stored in a single file.

---

## 🧠 Why a database (the problem it solves)

In Project 2 the data lived in a Python list in **RAM**, so it vanished on every
restart. Project 3 makes data **permanent** by saving it to a database file on disk.

### Where is the data actually stored? (important)

- SQLite writes everything to **one file**, e.g. **`positivus.db`**, created next to
  `main.py` **on the machine that runs the backend**.
- **GitHub stores only your code, NOT the data.** Add `positivus.db` to `.gitignore` —
  do not commit user data.
- **On your laptop** (development): the file sits in your `backend/` folder.
- **After deployment** (e.g. Hugging Face Spaces, Render, Railway): the file is created
  on **that host's disk**.

> ⚠️ **Critical deployment warning:** most free hosts (including Hugging Face Spaces'
> free tier) use **ephemeral storage** — when the app rebuilds/sleeps/restarts, the
> disk resets and **`positivus.db` (all user data) is wiped**.
> - For an internship **demo/submission**, that's usually fine.
> - For **real persistence**, either enable the host's **persistent storage** (paid),
>   or switch to a hosted DB like **Neon (PostgreSQL)** — same FastAPI code, just a
>   connection URL instead of a file.

---

## 🗃️ Schema design

### Table: `contacts`

| Column | Type | Notes |
|---|---|---|
| `id` | INTEGER | Primary Key, auto-increment |
| `name` | TEXT | visitor's name |
| `email` | TEXT | visitor's email |
| `message` | TEXT | message body |
| `contact_type` | TEXT | `sayHi` or `getQuote` |
| `created_at` | TEXT/TIMESTAMP | auto-set when row is created |

### Table: `subscribers`

| Column | Type | Notes |
|---|---|---|
| `id` | INTEGER | Primary Key, auto-increment |
| `email` | TEXT | unique recommended |
| `created_at` | TEXT/TIMESTAMP | auto-set |

---

## 📂 Folder structure to create

```
Project 3/
├── index.html          ┐
├── style.css           ├─ same frontend (copied from Project 2)
├── script.js           ┘
├── assets/
├── Docs/
├── README.md           (use Docs/README-Project-3.md)
└── backend/
    ├── main.py             endpoints (now call the database)
    ├── models.py           Pydantic models (same as P2)
    ├── database.py         ← NEW: SQLite connection + table creation
    ├── crud.py             ← NEW: Create / Read / Update / Delete functions
    ├── requirements.txt
    └── positivus.db        ← created at runtime (gitignored)
```

---

## 🧩 Example code

### `database.py` — connection + schema

```python
import sqlite3

DB_FILE = "positivus.db"

def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row     # rows behave like dicts
    return conn

def init_db():
    conn = get_conn()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT NOT NULL,
            message TEXT,
            contact_type TEXT DEFAULT 'sayHi',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    conn.close()
```

### `crud.py` — the four operations

```python
from database import get_conn

# CREATE
def create_contact(name, email, message, contact_type):
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO contacts (name, email, message, contact_type) VALUES (?,?,?,?)",
        (name, email, message, contact_type),
    )
    conn.commit(); conn.close()
    return cur.lastrowid

# READ
def get_contacts():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM contacts ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]

# UPDATE (example: change the message / mark handled)
def update_contact(contact_id, message):
    conn = get_conn()
    conn.execute("UPDATE contacts SET message=? WHERE id=?", (message, contact_id))
    conn.commit(); conn.close()

# DELETE
def delete_contact(contact_id):
    conn = get_conn()
    conn.execute("DELETE FROM contacts WHERE id=?", (contact_id,))
    conn.commit(); conn.close()
```

### `main.py` — wire CRUD into endpoints

```python
from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from models import ContactMessage, Subscriber
import crud, database

@asynccontextmanager
async def lifespan(app):
    database.init_db()          # create tables on startup
    yield

app = FastAPI(title="Positivus API", lifespan=lifespan)
# ... add CORS middleware (same as Project 2) ...

@app.post("/api/contact")
def add_contact(data: ContactMessage):
    crud.create_contact(data.name, data.email, data.message, data.contactType)
    return {"status": "success"}

@app.get("/api/contacts")
def list_contacts():
    return crud.get_contacts()

@app.put("/api/contacts/{contact_id}")
def edit_contact(contact_id: int, data: ContactMessage):
    crud.update_contact(contact_id, data.message)
    return {"status": "updated"}

@app.delete("/api/contacts/{contact_id}")
def remove_contact(contact_id: int):
    crud.delete_contact(contact_id)
    return {"status": "deleted"}
```

> The frontend `fetch()` calls from Project 2 **do not change** — the same
> `POST /api/contact` now persists to the database instead of a list.

---

## 👀 How to view / manage the stored data (your "admin panel")

| Method | How | Like… |
|---|---|---|
| **GET endpoints** | open `/api/contacts`, `/api/subscribers` → JSON | quick read |
| **`/docs` page** | FastAPI auto-UI → click to Read / Update / Delete | the easiest admin panel ✅ |
| **CRUD endpoints** | `PUT` to update, `DELETE` to delete | full management |
| **DB Browser for SQLite** | open `positivus.db` in the free GUI | pgAdmin / Neon dashboard |

So Read/Update/Delete all happen through your **CRUD endpoints** (triggered from
`/docs`) or by opening the `.db` file in **DB Browser for SQLite**.

---

## 🔐 Proper data handling notes

- Add a `.gitignore` containing `positivus.db` (don't commit user data).
- Keep Pydantic validation (from Project 2) — never trust raw input.
- Use parameterized SQL (`?` placeholders) — **never** string-format SQL (prevents SQL injection).
- Consider `UNIQUE` on `subscribers.email` to avoid duplicates.

---

## ✅ Project 3 acceptance checklist

- [x] `database.py` creates `contacts` + `subscribers` tables
- [x] `crud.py` implements Create, Read, Update, Delete
- [x] POST endpoints now **save to SQLite** (data survives restart)
- [x] GET endpoints **read from SQLite**
- [x] UPDATE + DELETE endpoints exist and work
- [x] `positivus.db` is gitignored
- [x] Verified data persists across server restarts
- [x] Demonstrated CRUD via `/docs` and/or DB Browser for SQLite

---

*Back to: `00-START-HERE.md` · TODO: `06-TODO-Checklist.md`*
