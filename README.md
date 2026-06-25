<div align="center">

# 🚀 DecodeLabs Full Stack Development Internship

### Batch 2026 · Built on the **Positivus** Digital Marketing Agency Website

**One website · Three projects · The complete full-stack journey**

`Frontend` ➜ `Backend API` ➜ `Database`

![Status](https://img.shields.io/badge/Project%201-Completed-B9FF66?style=for-the-badge&labelColor=191A23)
![Status](https://img.shields.io/badge/Project%202-Completed-B9FF66?style=for-the-badge&labelColor=191A23)
![Status](https://img.shields.io/badge/Project%203-Completed-B9FF66?style=for-the-badge&labelColor=191A23)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-Spaces-FFD21E?style=flat-square)

</div>

---

## 📊 Master Chart — The Three Projects at a Glance

> **Read this one table and you understand the entire internship.** Each project is one new layer added to the *same* Positivus website.

| | 1️⃣ **Project 1 — Frontend** | 2️⃣ **Project 2 — Backend API** | 3️⃣ **Project 3 — Database** |
|---|---|---|---|
| **Official goal** | Responsive frontend interface | Backend API for app logic | Connect backend to a database |
| **Scope** | Frontend **only** | Frontend **+** Backend | Frontend **+** Backend **+** Database |
| **Status** | ✅ **Completed** | ✅ **Completed** | ✅ **Completed** |
| **Tech stack** | HTML5 · CSS3 · Vanilla JS | Python · FastAPI · Uvicorn · Pydantic | SQLite (`sqlite3`) + CRUD |
| **What a form submission does** | *Fakes* success — data discarded | **Sends** to API, validated, kept in RAM (lost on restart) | **Saves** to SQLite — persists & is fully manageable |
| **Key deliverables** | `index.html` · `style.css` · `script.js` · `assets/` | `backend/main.py` · `models.py` · GET/POST endpoints | `database.py` · `crud.py` · PUT/DELETE endpoints |
| **Data storage** | None | In-memory Python list | `positivus.db` file on disk |
| **Key skills** | Responsive design, semantic HTML, UI | Server-side logic, REST, validation | Schema design, CRUD, data handling |
| **Run command** | `python -m http.server 5500` | `uvicorn main:app --reload` | `uvicorn main:app --reload` |
| **Folder** | [`Project 1/`](./Project%201) | [`Project 2/`](./Project%202) | [`Project 3/`](./Project%203) |
| **README** | [`Project 1/README.md`](./Project%201/README.md) | [`Project 2/README.md`](./Project%202/README.md) | [`Project 3/README.md`](./Project%203/README.md) |
| **Deep-dive doc** | [`03-Project-1-Frontend.md`](./Project%203/Docs/03-Project-1-Frontend.md) | [`04-Project-2-Backend.md`](./Project%203/Docs/04-Project-2-Backend.md) | [`05-Project-3-Database.md`](./Project%203/Docs/05-Project-3-Database.md) |

### 🔗 Live Links

| Resource | Link |
|---|---|
| 🌐 **Backend API (root)** | https://sahirahmed814-positivus.hf.space |
| 📖 **Interactive API docs / admin** | https://sahirahmed814-positivus.hf.space/docs |
| ❤️ **Health check** | https://sahirahmed814-positivus.hf.space/api/health |
| 🤗 **Hugging Face Space** | https://huggingface.co/spaces/sahirahmed814/Positivus |
| 🖥️ **Frontend (Vercel)** | https://decode-labs-internship-ten.vercel.app/ |

---

## 🧭 The Big Picture (one paragraph)

All three projects are built on a **single website** — *Positivus*, a digital-marketing-agency landing page. The "hook" that connects them is that the site has a **Contact form** and a **Newsletter form**. In **Project 1** the forms only *pretend* to work. **Project 2** makes them really send data to a FastAPI server that validates it. **Project 3** makes that data persist in a SQLite database with full Create/Read/Update/Delete. This gives a clean, real-world full-stack narrative — **form ➜ API ➜ database**.

```
Project 1  →  The form exists and looks good          (HTML / CSS / JS)        ✅
Project 2  →  The form sends data to a real server     (Python + FastAPI)       ✅
Project 3  →  The server saves that data to a database (SQLite + CRUD)          ✅
```

---

## 🗺️ Architecture & Evolution Diagram

```mermaid
flowchart LR
    subgraph P1["1️⃣ Project 1 — Frontend"]
        A[Browser<br/>HTML · CSS · JS]
        A -. "fake success<br/>data discarded" .-> X[🗑️]
    end

    subgraph P2["2️⃣ Project 2 — + Backend API"]
        B[Browser<br/>fetch&#40;&#41;]
        C[FastAPI<br/>validate + respond]
        D[(In-memory<br/>Python list<br/>⚠️ lost on restart)]
        B -- "POST /api/contact" --> C
        C --> D
        C -- "JSON reply" --> B
    end

    subgraph P3["3️⃣ Project 3 — + Database"]
        E[Browser<br/>fetch&#40;&#41;]
        F[FastAPI<br/>+ CRUD layer]
        G[(SQLite<br/>positivus.db<br/>✅ persists)]
        E -- "POST / GET / PUT / DELETE" --> F
        F <--> G
    end

    P1 ==> P2 ==> P3
```

---

## 🥪 The Full-Stack Layers (Restaurant Analogy)

```mermaid
flowchart TB
    User([👤 Visitor]) --> FE
    subgraph Stack[" "]
        FE["🍽️ FRONTEND — the dining room<br/>What the user sees · Positivus UI"]
        BE["👨‍🍳 BACKEND / API — the kitchen<br/>Receives orders, validates, processes"]
        DB["🥫 DATABASE — the pantry<br/>Stores ingredients long-term"]
        FE <--> BE
        BE <--> DB
    end
    FE -.->|Project 1| L1[HTML/CSS/JS]
    BE -.->|Project 2| L2[FastAPI]
    DB -.->|Project 3| L3[SQLite]
```

---

## 🛠️ Complete Tech Stack

### Frontend (Project 1)

| Technology | Purpose | Notes |
|---|---|---|
| **HTML5** | Page structure | Semantic landmarks: `<header> <nav> <main> <section> <footer>` |
| **CSS3** | Styling + responsiveness | Custom properties, **CSS Grid**, **Flexbox**, media queries, keyframe animations |
| **Vanilla JS (ES5/ES6)** | Interactivity | No libraries · IIFE module pattern · `IntersectionObserver` |
| **Google Fonts — Space Grotesk** | Typography | Loaded via `<link>` |

> **No build tools, no npm, no bundler, no frameworks** — per the DecodeLabs mandate to *master the fundamentals first*.

### Backend (Project 2)

| Technology | Purpose | Install |
|---|---|---|
| **Python 3.10+** | Backend language | https://python.org |
| **FastAPI** | Web/API framework | `pip install fastapi` |
| **Uvicorn** | ASGI server | `pip install uvicorn` |
| **Pydantic** | Data validation models | included with FastAPI |
| **email-validator** | Enables `EmailStr` | `pip install "pydantic[email]"` |

### Database (Project 3)

| Technology | Purpose | Notes |
|---|---|---|
| **SQLite** | Single-file relational DB | **Built into Python** via `sqlite3` — nothing to install |
| **DB Browser for SQLite** *(optional)* | GUI to view/edit the `.db` | https://sqlitebrowser.org |
| **Docker** | Containerized deploy | `backend/Dockerfile` for Hugging Face Spaces |
| **Hugging Face Spaces** | Free hosting | Docker Space, serves on port `7860` |

### 🚫 Deliberately NOT used
❌ Frontend frameworks (React/Vue/Angular/Bootstrap/Tailwind) · ❌ CSS preprocessors (Sass/Less) · ❌ jQuery

---

## 🎨 Design System

| Token | Value | Used for |
|---|---|---|
| 🟢 `--green` | `#B9FF66` | accents, highlights, active states, buttons |
| ⚫ `--dark` | `#191A23` | text, dark sections, primary buttons |
| ⚪ `--gray` | `#F3F3F3` | light card / section backgrounds |
| ◻️ `--white` | `#FFFFFF` | page background |
| 🔤 Font | **Space Grotesk** (300–700) | all text |
| 🟪 Radius | `45px` / `14px` / `7px` | cards, buttons, pills |
| 🌑 Shadow | `0 5px 0 #191A23` | signature "hard" offset shadow |

---

## 📐 The Positivus Page (Project 1 sections)

```mermaid
flowchart TB
    N[Navbar + Mobile Nav Overlay] --> H[Hero #home]
    H --> M[Brands Marquee]
    M --> S[Services #services · 6 cards]
    S --> CTA[CTA — Get your free proposal]
    CTA --> CS[Case Studies #about]
    CS --> WP[Working Process #process · Accordion]
    WP --> T[Team #team · 6 members]
    T --> TS[Testimonials #testimonials · Slider]
    TS --> C[Contact #contact · ✉️ Contact Form]
    C --> F[Footer · 📰 Newsletter Form]
```

**JavaScript features** (`script.js`, wrapped in an IIFE with `'use strict'`): sticky navbar with scroll-spy · hamburger mobile overlay · one-at-a-time accordion · auto-play testimonials slider (touch/swipe, dots, pause-on-hover) · `IntersectionObserver` scroll-reveal · `prefers-reduced-motion` support · form validation.

---

## 🔌 API Endpoints (Project 2 → Project 3)

| Method | Endpoint | CRUD | Purpose | Added in |
|---|---|---|---|---|
| `POST` | `/api/contact` | **C** | Save a contact submission | P2 → persists in P3 |
| `GET` | `/api/contacts` | **R** | List all contacts (newest first) | P2 → DB in P3 |
| `PUT` | `/api/contacts/{id}` | **U** | Update a contact (404 if missing) | **P3** |
| `DELETE` | `/api/contacts/{id}` | **D** | Delete a contact (404 if missing) | **P3** |
| `POST` | `/api/subscribe` | **C** | Save a subscriber (duplicates ignored) | P2 → persists in P3 |
| `GET` | `/api/subscribers` | **R** | List all subscribers | P2 → DB in P3 |
| `DELETE` | `/api/subscribers/{id}` | **D** | Delete a subscriber | **P3** |
| `GET` | `/api/health` | — | Health check + row counts | P2 |
| `GET` | `/` | — | API info / endpoint index | P3 |

> ✅ Validation is automatic via **Pydantic** — a malformed email is rejected with **HTTP 422** before any handler runs. All SQL uses **parameterized queries** (`?` placeholders) to prevent SQL injection.

### Request round-trip (Contact form)

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant JS as script.js (fetch)
    participant API as FastAPI
    participant DB as SQLite

    U->>JS: Fills form, clicks "Send Message"
    JS->>API: POST /api/contact {name, email, message, contactType}
    API->>API: Pydantic validates (EmailStr → 422 if bad)
    API->>DB: INSERT INTO contacts (...)  [parameterized]
    DB-->>API: new row id
    API-->>JS: {"status":"success", "id": 1}
    JS-->>U: "Message Sent! ✓"  (now honest)
```

---

## 🗃️ Database Schema (Project 3)

```mermaid
erDiagram
    CONTACTS {
        INTEGER id PK "auto-increment"
        TEXT name
        TEXT email "NOT NULL"
        TEXT message
        TEXT contact_type "sayHi | getQuote"
        TIMESTAMP created_at "default CURRENT_TIMESTAMP"
    }
    SUBSCRIBERS {
        INTEGER id PK "auto-increment"
        TEXT email "NOT NULL · UNIQUE"
        TIMESTAMP created_at "default CURRENT_TIMESTAMP"
    }
```

**`contacts`** — `id`, `name`, `email`, `message`, `contact_type`, `created_at`
**`subscribers`** — `id`, `email` (unique), `created_at`

> The database file location is resolved **safely at startup**: `DB_PATH` env var (if writable) → next to the code → system temp dir. This means the app never crashes if a configured path (like `/data` on a free tier) is read-only.

---

## 📂 Repository Structure

```
DecodeLabs Internship/
├── README.md                  ← you are here (master overview)
│
├── Project 1/                 ✅ Frontend only
│   ├── index.html  style.css  script.js
│   ├── positivus-landing.html (early single-file reference)
│   ├── assets/                logos, illustrations, team photos
│   ├── Docs/                  full documentation (00–07)
│   └── README.md
│
├── Project 2/                 ✅ Frontend + Backend
│   ├── index.html  style.css  script.js  assets/   (copied from P1)
│   ├── Docs/
│   ├── backend/
│   │   ├── main.py            FastAPI app + endpoints
│   │   ├── models.py          Pydantic validation models
│   │   └── requirements.txt
│   └── README.md
│
└── Project 3/                 ✅ Frontend + Backend + Database
    ├── index.html  style.css  script.js  assets/
    ├── .gitignore             ignores positivus.db
    ├── Docs/
    ├── backend/
    │   ├── main.py            endpoints now call the database
    │   ├── models.py          Pydantic models
    │   ├── database.py        SQLite connection + table creation
    │   ├── crud.py            Create / Read / Update / Delete
    │   ├── requirements.txt
    │   ├── Dockerfile         Hugging Face Docker Space
    │   ├── README.md          Space card (sdk: docker, port 7860)
    │   └── positivus.db       created at runtime (gitignored)
    └── README.md
```

> **Copy-forward strategy:** Project 2 = copy of Project 1 + `backend/`. Project 3 = copy of Project 2 + the database layer. Because `Docs/` travels with each folder, the full plan is always present no matter which folder you open. Each folder is **self-contained and independently runnable** — making the progression obvious to reviewers.

---

## ▶️ How to Run

### Frontend only (Project 1)
```bash
cd "Project 1"
python -m http.server 5500
# open http://127.0.0.1:5500/index.html
```

### Full stack (Project 2 / Project 3)
```bash
# 1) Start the backend
cd "Project 3/backend"
pip install -r requirements.txt
uvicorn main:app --reload
#   API:  http://127.0.0.1:8000
#   Docs: http://127.0.0.1:8000/docs   ← interactive admin / test page

# 2) In a second terminal, serve the frontend
cd "Project 3"
python -m http.server 5500
# open http://127.0.0.1:5500/index.html
```

Submit a form, then open `http://127.0.0.1:8000/api/contacts`. In **Project 3** the data **survives a server restart** (it didn't in Project 2).

> 💡 `script.js` auto-selects the backend: `localhost`/`127.0.0.1` → local API; otherwise → the deployed Hugging Face API.

---

## 👀 Where the Data Lives & How to Manage It

| Method | How | Like… |
|---|---|---|
| **GET endpoints** | open `/api/contacts`, `/api/subscribers` → JSON | quick read |
| **`/docs` page** | FastAPI auto-UI → click to Read / Update / Delete | the easiest admin panel ✅ |
| **CRUD endpoints** | `PUT` to update, `DELETE` to remove | full management |
| **DB Browser for SQLite** | open `positivus.db` in the free GUI | pgAdmin / Neon dashboard |

> ⚠️ **Deployment note:** on free hosts (Hugging Face Spaces free tier) storage is **ephemeral** — `positivus.db` is wiped on rebuild/restart. Fine for the internship demo. For true persistence, enable the host's **paid persistent storage** (set `DB_PATH=/data/positivus.db`) or switch to a hosted DB like **Neon (PostgreSQL)** — same FastAPI code, just a connection URL.

---

## ✅ Progress Checklist

```mermaid
gantt
    title DecodeLabs Internship — Build Progression
    dateFormat YYYY-MM-DD
    axisFormat %b %d
    section Project 1 — Frontend
    Responsive UI, JS, forms (fake)      :done, p1, 2026-06-22, 1d
    section Project 2 — Backend
    FastAPI endpoints + fetch() wiring   :done, p2, 2026-06-23, 1d
    section Project 3 — Database
    SQLite + CRUD + deploy               :done, p3, 2026-06-24, 1d
```

| Project | Build | Verified | GitHub / Submit |
|---|---|---|---|
| **1 — Frontend** | ✅ | ✅ responsive mobile → 4K, a11y | ⬜ |
| **2 — Backend** | ✅ | ✅ `/docs`, 422 on bad email, GET shows data | ⬜ |
| **3 — Database** | ✅ | ✅ persists across restart, full CRUD | ⬜ |

---

## 📚 Documentation Index

The complete A–Z documentation lives in each project's **`Docs/`** folder (identical across all three). Start with **[`00-START-HERE.md`](./Project%203/Docs/00-START-HERE.md)**.

| File | What's inside |
|---|---|
| [`00-START-HERE.md`](./Project%203/Docs/00-START-HERE.md) | Documentation index & entry point |
| [`01-Internship-Overview.md`](./Project%203/Docs/01-Internship-Overview.md) | DecodeLabs info + the 3 official project briefs |
| [`02-Tech-Stack.md`](./Project%203/Docs/02-Tech-Stack.md) | Full tech stack, versions, install commands |
| [`03-Project-1-Frontend.md`](./Project%203/Docs/03-Project-1-Frontend.md) | Frontend architecture, sections, JS, design system |
| [`04-Project-2-Backend.md`](./Project%203/Docs/04-Project-2-Backend.md) | FastAPI endpoints, validation, `fetch()` wiring |
| [`05-Project-3-Database.md`](./Project%203/Docs/05-Project-3-Database.md) | SQLite schema, CRUD, storage, deployment |
| [`06-TODO-Checklist.md`](./Project%203/Docs/06-TODO-Checklist.md) | Master checklist for P1/P2/P3 |
| [`07-Folder-Structure-and-Workflow.md`](./Project%203/Docs/07-Folder-Structure-and-Workflow.md) | Copy-forward strategy + GitHub plan |
| [`Full Stack Projects - Complete Guide.md`](./Project%203/Internship%20Documents/Full%20Stack%20Projects%20-%20Complete%20Guide.md) | The complete narrative guide |

---

## 🏢 About the Program

> **Program:** Full Stack Development — Industrial Training Kit
> **Organization:** DecodeLabs · **Batch:** 2026
> **Website used for all projects:** Positivus (digital marketing agency landing page)

**Rules from the official kit**
- ✅ Complete **Project 1** to unlock the others.
- 🏆 All projects must be **verified for quality**.
- 🚫 **No frameworks** — master the fundamentals first.

**DecodeLabs contact**
📞 +91 89330 06408 · ✉️ decodelabs.tech@gmail.com · 🌎 www.decodelabs.tech · 📍 Greater Lucknow, India

---

<div align="center">

### 🎓 *form (P1) ➜ API receives it (P2) ➜ database saves it (P3)*

**DecodeLabs Internship · Batch 2026 · Full Stack Development**

*Frontend + Backend + Database — all on one Positivus website.*

</div>
