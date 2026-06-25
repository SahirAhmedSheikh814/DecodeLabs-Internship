# Positivus — Project 1: Responsive Frontend Interface

> **DecodeLabs Full Stack Development Internship — Batch 2026**
> **Project 1 of 3 — Frontend Only (✅ Completed)**

This folder contains **Project 1** of the DecodeLabs Full Stack internship: a fully
responsive, multi-section landing page for **Positivus**, a fictional digital
marketing agency. It is built with **pure HTML, CSS, and vanilla JavaScript — no
frameworks** — exactly as the project brief requires.

---

## 📌 What this project is

| | |
|---|---|
| **Project** | Project 1 — Responsive Frontend Interface |
| **Scope of this folder** | **Frontend only** (no backend, no database) |
| **Tech** | HTML5, CSS3, Vanilla JavaScript |
| **Status** | ✅ **Completed** |
| **Next project** | Project 2 adds a Python + FastAPI backend |

> ℹ️ Projects 2 and 3 reuse this exact frontend and add layers on top of it.
> The complete plan for all three projects lives in the **[`Docs/`](./Docs)** folder —
> start with **[`Docs/00-START-HERE.md`](./Docs/00-START-HERE.md)**.

---

## 🚀 Live Demo

🌐 **Live site (Vercel):** https://decode-labs-internship-ten.vercel.app/

> The Positivus website is deployed on **Vercel**.

---

## 🗂️ Folder structure

```
Project 1/
├── index.html              # The full Positivus landing page (semantic HTML5)
├── style.css               # All styling + responsive breakpoints
├── script.js               # All interactivity (vanilla JS)
├── positivus-landing.html  # Earlier/alternate single-file version (reference)
├── assets/                 # Images, illustrations, logos, team photos
├── README.md               # ← you are here
└── Docs/                   # Full A–Z documentation for Projects 1, 2 & 3
```

---

## ✅ Project 1 requirements — and how they are met

The brief (see `Docs/01-Internship-Overview.md`) asks for:

| Requirement (from the brief) | Status | Where |
|---|---|---|
| Use HTML, CSS, and basic JavaScript | ✅ | `index.html`, `style.css`, `script.js` |
| Responsive layout for different screen sizes | ✅ | breakpoints at 360 / 480 / 768 / 1024 / 1100 / 1280 / 1536 / 1920 / 2560 px |
| Clean and user-friendly UI | ✅ | matches the Positivus design |
| Semantic HTML5 (`<header> <nav> <main> <section> <footer>`) | ✅ | `index.html` |
| Mobile-first, CSS Grid + Flexbox | ✅ | `style.css` |
| No frameworks ("master the fundamentals first") | ✅ | hand-written CSS/JS |
| Interactivity (basic state / logic) | ✅ | see features below |

---

## ✨ Features (interactivity in `script.js`)

- **Sticky navbar** with scroll shadow and scroll-spy (active link highlights the current section)
- **Hamburger menu** with full-screen mobile overlay (open/close, Escape key, close on link click)
- **Accordion** for the "Working Process" section (one open at a time)
- **Testimonials slider** — auto-play, prev/next buttons, dots, touch/swipe, pause on hover, responsive cards-per-view
- **Contact form** + **Newsletter form** with basic validation
- **Scroll-reveal animations** via `IntersectionObserver`
- **Reduced-motion support** (`prefers-reduced-motion`)

> ⚠️ **Important for Project 2:** the Contact and Newsletter forms currently *fake*
> success — they show "Message Sent ✓" but the data is thrown away because there is
> no server yet. **Wiring these forms to a real backend is exactly what Project 2
> does.** See `Docs/04-Project-2-Backend.md`.

---

## 🎨 Design system (quick reference)

| Token | Value | Use |
|---|---|---|
| Primary green | `#B9FF66` | highlights, buttons, accents |
| Dark | `#191A23` | text, dark sections, buttons |
| Gray | `#F3F3F3` | card / section backgrounds |
| White | `#FFFFFF` | base background |
| Font | **Space Grotesk** (Google Fonts) | everything |

---

## ▶️ How to run

No build step, no dependencies. Just open the file:

```bash
# Option A — double-click index.html, OR
# Option B — serve it locally (recommended, avoids any path issues):
python -m http.server 5500
# then open http://127.0.0.1:5500/index.html
```

---

## 📚 Full documentation

Everything about **all three projects** (overview, tech stack, per-project deep dives,
TODO checklist, folder/workflow plan, and ready-made READMEs for Projects 2 & 3) is in
the **[`Docs/`](./Docs)** folder. New here? Open **[`Docs/00-START-HERE.md`](./Docs/00-START-HERE.md)** first.

---

*DecodeLabs Internship · Batch 2026 · Project 1 — Frontend · Status: ✅ Completed*
