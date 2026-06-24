# 01 — Internship Overview & Official Project Briefs

> **Program:** Full Stack Development — Industrial Training Kit
> **Organization:** DecodeLabs
> **Batch:** 2026
> **Website used for all projects:** Positivus (a digital marketing agency landing page)

---

## 🏢 About the program

This is a 3-project Full Stack Development internship by **DecodeLabs**. The projects
are designed to be completed **in order** on the **same website**, each one adding a
new layer of the stack:

> Project 1 (Frontend) → Project 2 (Backend API) → Project 3 (Database)

### DecodeLabs contact (from the official kit)

- 📞 +91 89330 06408
- ✉️ decodelabs.tech@gmail.com
- 🌎 www.decodelabs.tech
- 📍 Greater Lucknow, India

---

## 📋 Qualification / submission rules (from the Project 1 kit)

- **Requirement:** Complete **Project 1** to unlock the other projects.
- **Standard:** All projects must be **verified for quality**.
- **Mandatory:** Project 1 is the essential starting point for every intern.
- **Mandate:** **No frameworks** — master the fundamentals first (plain HTML/CSS/JS).

---

## 1️⃣ Project 1 — Responsive Frontend Interface

**Goal:** Create a responsive frontend interface for a simple web application.

**Key Requirements**
- Use **HTML, CSS, and basic JavaScript**
- **Responsive layout** for different screen sizes
- **Clean and user-friendly UI**

**From the kit's deeper guidance**
- **Semantic HTML5**: `<header>`, `<nav>`, `<main>`, `<article>`, `<footer>` — the right element for the right job (better accessibility + SEO).
- **Mobile-first strategy**: start with a single column, then use `min-width` media queries to expand.
  - **Tablet** breakpoint: **768px**
  - **Desktop** breakpoint: **1024px**
- **CSS Grid** for macro page layout; **Flexbox** for micro components.
- Use `clamp()` for fluid typography.
- **2025 aesthetic** (warm, grounded): suggested palette *Mocha Mousse*, *Ethereal Blue*, *Moonlit Grey*; max 2 font families / 3 weights. *(Our Positivus build uses its own brand palette — see `02-Tech-Stack.md`.)*
- **Accessibility**: strict WCAG adherence, semantic landmarks for screen readers.

**Key Skills:** Frontend development, responsive design, UI basics.

**Status in this repo:** ✅ **Completed** — see `03-Project-1-Frontend.md`.

---

## 2️⃣ Project 2 — Backend API Development

**Goal:** Develop a simple backend API to handle application logic.

**Key Requirements**
- Create **API endpoints (GET / POST)**
- **Handle user input and responses**
- **Validate basic data**

**Key Skills:** Backend development, server-side logic, API concepts.

**Our chosen stack:** **Python + FastAPI** (with Pydantic for validation, Uvicorn as the server).

**Status in this repo:** ⬜ To build — full plan in `04-Project-2-Backend.md`.

---

## 3️⃣ Project 3 — Database Integration

**Goal:** Connect the backend with a database to store and retrieve data.

**Key Requirements**
- Design a **simple database schema**
- Perform basic **CRUD operations** (Create, Read, Update, Delete)
- Ensure **proper data handling**

**Key Skills:** Databases, CRUD operations, data storage.

**Our chosen stack:** **SQLite** (single-file database, built into Python).

**Status in this repo:** ⬜ To build — full plan in `05-Project-3-Database.md`.

---

## 🔗 How the three projects connect (the "story")

The Positivus site contains **two forms**:

1. **Contact form** (Contact section): `name`, `email`, `message`, and a radio
   choice `contactType` = `sayHi` | `getQuote`.
2. **Newsletter form** (footer): `email` → Subscribe.

| Project | What happens to a form submission |
|---|---|
| **P1** | The form looks good but **fakes** success — data is discarded. |
| **P2** | The form **sends** data to a FastAPI endpoint, which validates + responds. Data lives in memory (lost on restart). |
| **P3** | The endpoint **saves** the data into a SQLite database, so it persists; you can Read/Update/Delete it. |

This gives a clean, real-world full-stack narrative for the DecodeLabs reviewers.

---

*Next: `02-Tech-Stack.md`*
