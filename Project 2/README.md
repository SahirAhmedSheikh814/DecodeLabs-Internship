# Positivus — Project 2: Frontend + Backend API

> **DecodeLabs Full Stack Development Internship — Batch 2026**
> **Project 2 of 3 — Frontend + Backend API**

This folder contains **Project 2**: the same **Positivus** frontend from Project 1,
now connected to a real **Python + FastAPI** backend. The Contact and Newsletter forms
no longer fake success — they send data to live API endpoints that validate and
process it.

---

## 📌 What this project is

| | |
|---|---|
| **Project** | Project 2 — Backend API Development |
| **Scope** | **Frontend + Backend** (no database yet) |
| **Frontend tech** | HTML5, CSS3, Vanilla JavaScript |
| **Backend tech** | Python, **FastAPI**, Uvicorn, Pydantic |
| **Data storage** | In-memory (Python list) — resets on restart *(database comes in Project 3)* |
| **Status** | ✅ **Completed** |

---

## 🚀 Live Demo

🌐 **Live frontend (Vercel):** https://decode-labs-internship-ten.vercel.app/

> On the deployed site, `script.js` auto-selects the backend — using the live API
> when served from Vercel and the local API when run on `localhost`.

---

## 🗂️ Folder structure

```
Project 2/
├── index.html          # Positivus frontend (from Project 1)
├── style.css
├── script.js           # forms now call the API via fetch()
├── assets/
├── README.md           # this file
├── Docs/               # full documentation for all 3 projects
└── backend/
    ├── main.py             # FastAPI app + endpoints
    ├── models.py           # Pydantic validation models
    └── requirements.txt    # Python dependencies
```

---

## 🔌 API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/contact` | Receive + validate a contact submission |
| `POST` | `/api/subscribe` | Receive + validate a newsletter email |
| `GET`  | `/api/contacts` | List all contact submissions |
| `GET`  | `/api/subscribers` | List all subscribers |
| `GET`  | `/api/health` | Health check |

Data validation is automatic via **Pydantic** (`EmailStr` rejects invalid emails with HTTP 422).

---

## ▶️ How to run

**1. Start the backend**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
- API: `http://127.0.0.1:8000`
- Interactive test page / admin: `http://127.0.0.1:8000/docs`

**2. Open the frontend**
```bash
# from the Project 2 root, in a second terminal:
python -m http.server 5500
# open http://127.0.0.1:5500/index.html
```

Submit the Contact or Newsletter form, then open `http://127.0.0.1:8000/api/contacts`
to see the stored submission.

---

## ⚠️ Note on data persistence

Project 2 stores submissions in memory (a Python list), so **data is lost when the
server restarts**. Making it permanent is the job of **Project 3** (SQLite database).

---

## 📚 Documentation

Full details for all three projects are in the **`Docs/`** folder. Start with
`Docs/00-START-HERE.md`. Project 2 specifics: `Docs/04-Project-2-Backend.md`.

---

*DecodeLabs Internship · Batch 2026 · Project 2 — Frontend + Backend*
