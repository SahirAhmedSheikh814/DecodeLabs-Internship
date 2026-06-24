# 02 — Tech Stack (A–Z)

> The complete list of technologies used across all three projects, why each is used,
> and how to install/run it. **No frontend frameworks** are used (per the DecodeLabs
> mandate) — only the fundamentals.

---

## 🧱 Project 1 — Frontend

| Technology | Purpose | Notes |
|---|---|---|
| **HTML5** | Page structure | Semantic landmarks: `<header> <nav> <main> <section> <footer>` |
| **CSS3** | Styling + responsiveness | Custom properties (variables), **CSS Grid**, **Flexbox**, media queries, keyframe animations |
| **Vanilla JavaScript (ES5/ES6)** | Interactivity | No libraries. IIFE module pattern, `IntersectionObserver`, event listeners |
| **Google Fonts — Space Grotesk** | Typography | Loaded via `<link>` in `index.html` |

**No build tools, no npm, no bundler.** Open `index.html` directly or serve with any
static server.

### Design tokens (defined in `style.css` `:root`)

```css
--green:  #B9FF66;   /* primary accent */
--dark:   #191A23;   /* text / dark sections */
--gray:   #F3F3F3;   /* light card backgrounds */
--white:  #ffffff;
font-family: 'Space Grotesk', sans-serif;
```

### Responsive breakpoints actually implemented

`max-width`: 1280px, 1100px, 1024px, 768px, 480px, 360px
`min-width`: 1536px, 1920px, 2560px
(The brief only *requires* 768px and 1024px — this project exceeds it.)

---

## ⚙️ Project 2 — Backend (added on top of the frontend)

| Technology | Purpose | Install |
|---|---|---|
| **Python 3.10+** | Backend language | https://python.org |
| **FastAPI** | Web/API framework | `pip install fastapi` |
| **Uvicorn** | ASGI server that runs FastAPI | `pip install uvicorn` |
| **Pydantic** | Data validation models (comes with FastAPI) | included |
| **email-validator** | Enables `EmailStr` validation | `pip install "pydantic[email]"` |

### Install everything for Project 2

```bash
pip install fastapi uvicorn "pydantic[email]"
```

`requirements.txt` (create inside `backend/`):

```
fastapi
uvicorn[standard]
pydantic[email]
```

### Run the backend

```bash
cd backend
uvicorn main:app --reload
# API:        http://127.0.0.1:8000
# Auto docs:  http://127.0.0.1:8000/docs   <-- free interactive test page
```

---

## 🗄️ Project 3 — Database (added on top of the backend)

| Technology | Purpose | Notes |
|---|---|---|
| **SQLite** | Single-file relational database | **Built into Python** via the `sqlite3` module — nothing to install |
| **DB Browser for SQLite** *(optional)* | GUI to view/edit the `.db` file | https://sqlitebrowser.org — like pgAdmin/Neon dashboard |

> **Why SQLite?** Zero setup, no separate server, lives in one file
> (`positivus.db`), and the SQL is portable if you later upgrade to PostgreSQL/MySQL.

*(Optional upgrade path: SQLAlchemy ORM can be added, but raw `sqlite3` is enough to
satisfy the CRUD requirement and is simpler to read.)*

---

## 🛠️ Tools used across all projects

| Tool | Purpose |
|---|---|
| **Git + GitHub** | Version control + submission to DecodeLabs |
| **VS Code** (or any IDE) | Editing |
| **Browser DevTools** | Responsive testing, network inspection |
| **`python -m http.server`** | Quick static preview of the frontend |

---

## 🚫 What we deliberately do NOT use

- ❌ No frontend frameworks (React, Vue, Angular, Bootstrap, Tailwind) — DecodeLabs mandate.
- ❌ No CSS preprocessors (Sass/Less) — plain CSS only.
- ❌ No jQuery — vanilla JS only.

---

*Next: `03-Project-1-Frontend.md`*
