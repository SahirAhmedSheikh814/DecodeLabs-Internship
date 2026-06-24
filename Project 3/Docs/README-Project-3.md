# Positivus — Project 3: Frontend + Backend + Database

> **📋 This is the ready-to-use README for the _Project 3_ folder.**
> When you create the `Project 3` folder (by copying Project 2), copy this file's
> contents into `Project 3/README.md`.

---

> **DecodeLabs Full Stack Development Internship — Batch 2026**
> **Project 3 of 3 — Frontend + Backend + Database**

This folder contains **Project 3**: the complete full-stack application. The same
**Positivus** frontend and **FastAPI** backend from Project 2, now backed by a
**SQLite database** so submissions are stored permanently and can be managed with full
**CRUD** (Create, Read, Update, Delete).

---

## 📌 What this project is

| | |
|---|---|
| **Project** | Project 3 — Database Integration |
| **Scope** | **Frontend + Backend + Database** (the full stack) |
| **Frontend tech** | HTML5, CSS3, Vanilla JavaScript |
| **Backend tech** | Python, FastAPI, Uvicorn, Pydantic |
| **Database** | **SQLite** (`positivus.db`, built into Python) |
| **Status** | ⬜ In progress / to complete |

---

## 🗂️ Folder structure

```
Project 3/
├── index.html          # Positivus frontend
├── style.css
├── script.js           # forms call the API via fetch()
├── assets/
├── README.md           # this file
├── .gitignore          # ignores positivus.db
├── Docs/               # full documentation for all 3 projects
└── backend/
    ├── main.py             # endpoints now call the database
    ├── models.py           # Pydantic validation models
    ├── database.py         # SQLite connection + table creation
    ├── crud.py             # Create / Read / Update / Delete
    ├── requirements.txt
    └── positivus.db        # the database file (created at runtime, gitignored)
```

---

## 🗃️ Database schema

**`contacts`** — `id`, `name`, `email`, `message`, `contact_type`, `created_at`
**`subscribers`** — `id`, `email`, `created_at`

---

## 🔌 API endpoints (with full CRUD)

| Method | Endpoint | CRUD | Purpose |
|---|---|---|---|
| `POST` | `/api/contact` | **C** | Save a contact submission |
| `GET`  | `/api/contacts` | **R** | List all contacts |
| `PUT`  | `/api/contacts/{id}` | **U** | Update a contact |
| `DELETE` | `/api/contacts/{id}` | **D** | Delete a contact |
| `POST` | `/api/subscribe` | **C** | Save a subscriber |
| `GET`  | `/api/subscribers` | **R** | List all subscribers |
| `GET`  | `/api/health` | — | Health check |

---

## ▶️ How to run

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
- API: `http://127.0.0.1:8000`
- Interactive admin / test page: `http://127.0.0.1:8000/docs`

Then serve the frontend (`python -m http.server 5500`) and submit a form. Unlike
Project 2, **the data now survives a server restart**.

---

## 👀 Where the data lives & how to manage it

- All data is saved in **`backend/positivus.db`** on the machine running the backend
  (your PC locally, or the host after deployment).
- **Do not commit `positivus.db`** — it's in `.gitignore`. GitHub stores code, not data.
- **View / edit data** via: the `GET` endpoints, the `/docs` page (Read/Update/Delete),
  or by opening `positivus.db` in **[DB Browser for SQLite](https://sqlitebrowser.org/)**.

> ⚠️ **Deployment note:** on free hosts (e.g. Hugging Face Spaces free tier) storage is
> **ephemeral** — `positivus.db` is wiped on rebuild/restart. Fine for a demo; for true
> persistence use the host's paid persistent storage or a hosted DB like **Neon
> (PostgreSQL)**.

---

## 📚 Documentation

Full details for all three projects are in the **`Docs/`** folder. Start with
`Docs/00-START-HERE.md`. Project 3 specifics: `Docs/05-Project-3-Database.md`.

---

*DecodeLabs Internship · Batch 2026 · Project 3 — Full Stack (Frontend + Backend + Database)*
