# 06 — Master TODO Checklist (Projects 1, 2, 3)

> Single source of truth for progress across all three projects. **Update the
> checkboxes and the status table as I complete tasks.** This file is copied forward
> into Project 2 and Project 3, so it always reflects the whole internship.

---

## 📊 Status at a glance

| Project | Scope | Status |
|---|---|---|
| **Project 1** | Frontend only | ✅ **Completed** |
| **Project 2** | Frontend + Backend (FastAPI) | ✅ **Completed** |
| **Project 3** | Frontend + Backend + Database (SQLite) | ✅ **Completed** |

> Legend: ✅ done · 🟡 in progress · ⬜ not started

---

## 1️⃣ Project 1 — Responsive Frontend ✅ COMPLETED

- [x] Semantic HTML5 structure (`header/nav/main/section/footer`)
- [x] Responsive layout (mobile → desktop → 4K)
- [x] CSS Grid + Flexbox
- [x] Clean, branded, user-friendly UI (Positivus design)
- [x] Vanilla JS interactivity (navbar, hamburger, accordion, slider, scroll-reveal)
- [x] Contact form + Newsletter form present (currently fake submit)
- [x] Accessibility: labels, `aria-*`, reduced-motion support
- [x] `README.md` written
- [x] Documentation (`Docs/`) created
- [x] Pushed to GitHub
- [ ] Submitted to DecodeLabs

---

## 2️⃣ Project 2 — Backend API (FastAPI) ✅ COMPLETED

**Setup**
- [x] Create `Project 2` folder (copy ALL of Project 1 into it)
- [x] Replace `README.md` with `Docs/README-Project-2.md` content
- [x] Create `backend/` folder
- [x] Add `requirements.txt` (`fastapi`, `uvicorn[standard]`, `pydantic[email]`)
- [x] `pip install -r backend/requirements.txt`

**Build the API**
- [x] `models.py` — `ContactMessage`, `Subscriber` (Pydantic + `EmailStr`)
- [x] `main.py` — create FastAPI app + CORS middleware
- [x] `POST /api/contact` (validate + store in memory)
- [x] `POST /api/subscribe`
- [x] `GET /api/contacts`
- [x] `GET /api/subscribers`
- [x] `GET /api/health`

**Wire the frontend**
- [x] Edit `script.js`: replace fake contact-form success with real `fetch()`
- [x] Edit `script.js`: wire newsletter form to `/api/subscribe`
- [x] Use a single `API` base-URL constant

**Verify**
- [x] Test all endpoints via `http://127.0.0.1:8000/docs`
- [x] Submit the real website forms and confirm GET shows the data
- [x] Confirm invalid email returns 422
- [x] Update this file → mark Project 2 ✅
- [x] Pushed to GitHub
- [ ] Submitted to DecodeLabs

---

## 3️⃣ Project 3 — Database Integration (SQLite) ✅ COMPLETED

**Setup**
- [x] Create `Project 3` folder (copy ALL of Project 2 into it)
- [x] Replace `README.md` with `Docs/README-Project-3.md` content
- [x] Add `.gitignore` containing `positivus.db`

**Build the database layer**
- [x] `database.py` — connection + `init_db()` creating `contacts` + `subscribers`
- [x] `crud.py` — Create, Read, Update, Delete functions
- [x] Call `init_db()` on app startup (lifespan)

**Connect endpoints to the DB**
- [x] `POST /api/contact` → `crud.create_contact()` (now persists)
- [x] `POST /api/subscribe` → save subscriber
- [x] `GET /api/contacts` / `GET /api/subscribers` → read from DB
- [x] `PUT /api/contacts/{id}` → update
- [x] `DELETE /api/contacts/{id}` → delete

**Verify**
- [x] Data survives a server restart
- [x] Demonstrate full CRUD via `/docs`
- [ ] (Optional) open `positivus.db` in DB Browser for SQLite
- [x] Confirm `positivus.db` is gitignored (not uploaded)
- [x] Update this file → mark Project 3 ✅
- [x] Pushed to GitHub
- [ ] Submitted to DecodeLabs

---

## 📝 How to mark a project complete

1. Tick all its checkboxes above.
2. Change its row in the **Status at a glance** table to ✅ **Completed**.
3. Update the project's own `README.md` status line.
4. Commit + push to GitHub.

---

*See `07-Folder-Structure-and-Workflow.md` for the copy-forward + GitHub steps.*
