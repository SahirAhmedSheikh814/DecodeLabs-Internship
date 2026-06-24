# 07 — Folder Structure & Workflow (Copy-Forward + GitHub)

> How the three project folders relate, how to build each one by copying the previous,
> and how to upload everything to GitHub so the DecodeLabs team sees a clear progression.

---

## 🏗️ The top-level structure

```
Decode Labs Internship/            ← the folder you upload to GitHub
├── Project 1/                     ← Frontend only            ✅ done
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   ├── assets/
│   ├── Docs/                      ← all documentation (this folder)
│   └── README.md                  ← Project 1 README (frontend)
│
├── Project 2/                     ← Frontend + Backend        ⬜ build later
│   ├── index.html  style.css  script.js  assets/   (copied from P1)
│   ├── Docs/                                        (copied from P1)
│   ├── backend/                   ← NEW: FastAPI
│   └── README.md                  ← from Docs/README-Project-2.md
│
└── Project 3/                     ← Frontend + Backend + DB    ⬜ build later
    ├── index.html  style.css  script.js  assets/   (copied from P2)
    ├── Docs/                                        (copied from P2)
    ├── backend/  + database.py + crud.py + positivus.db
    └── README.md                  ← from Docs/README-Project-3.md
```

Each folder is **self-contained and independently runnable** — exactly what makes the
progression obvious to reviewers.

---

## 🔁 The copy-forward workflow

### Step 1 — Project 1 (done)
Frontend complete. `Docs/` + `README.md` created.

### Step 2 — Build Project 2
1. Inside `Decode Labs Internship/`, create a new folder **`Project 2`**.
2. **Copy everything** from `Project 1` into `Project 2` (including `Docs/`).
3. Open your editor inside `Project 2`.
4. *"Read `Docs/00-START-HERE.md` first, then build Project 2."*
5. Follow `Docs/04-Project-2-Backend.md`. Build the `backend/` folder + wire `script.js`.
6. Replace the copied `README.md` with the content of **`Docs/README-Project-2.md`**.
7. Tick off Project 2 in `Docs/06-TODO-Checklist.md`.

### Step 3 — Build Project 3
1. Create folder **`Project 3`**.
2. **Copy everything** from `Project 2` into `Project 3`.
3. *"Read `Docs/00-START-HERE.md` first, then build Project 3."*
4. Follow `Docs/05-Project-3-Database.md`. Add `database.py` + `crud.py` + CRUD endpoints.
5. Replace `README.md` with **`Docs/README-Project-3.md`**.
6. Add `.gitignore` with `positivus.db`.
7. Tick off Project 3 in the checklist.

> ✅ Because `Docs/` is copied forward each time, the full plan is always present in
> whichever folder you're working in — even without the original chat.

---

## 🐙 GitHub upload plan

You want the DecodeLabs team to clearly see: P1 = frontend, P2 = frontend+backend,
P3 = frontend+backend+database. A single repository with three folders does this best.

```bash
cd "Decode Labs Internship"
git init
# create a .gitignore (see below) BEFORE committing
git add .
git commit -m "DecodeLabs internship: Project 1 (frontend) complete"
git branch -M main
git remote add origin https://github.com/<your-username>/decodelabs-internship.git
git push -u origin main
```

Then commit again after each project:

```bash
git add .
git commit -m "Project 2: FastAPI backend complete"
git push
# ...later...
git commit -m "Project 3: SQLite database integration complete"
git push
```

### Recommended root `.gitignore`

```
# Python
__pycache__/
*.pyc
venv/
.venv/
env/

# SQLite database — NEVER commit user data
*.db
positivus.db

# OS / editor
.DS_Store
Thumbs.db
.vscode/
.idea/
```

> ⚠️ Add `.gitignore` **before** your first `git add .` so the database file and
> virtual-env are never tracked.

---

## 💡 Why this structure is good for reviewers

- **Visual progression** — three folders = three clearly separable milestones.
- **Each runs on its own** — reviewers can open any folder and run it.
- **Docs travel with the code** — context is never lost.
- **Clean history** — one commit per project shows the journey.

---

*Back to `00-START-HERE.md`.*
