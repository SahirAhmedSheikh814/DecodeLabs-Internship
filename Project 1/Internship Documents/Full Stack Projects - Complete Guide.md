# Full Stack Internship — Complete Guide (Projects 1, 2 & 3)

**Prepared for:** Positivus Digital Marketing Agency website
**Batch:** 2026 | DecodeLabs
**Goal:** Complete all 3 projects on the SAME Positivus website before the 25th.

---

## TL;DR (The One-Line Answer)

> **I do NOT need to build a separate website. All three projects can be completed on the single Positivus website.** Each project is just one more layer added on top of the same project.

```
Project 1: The form exists and looks good      (frontend)    ← ALREADY DONE
Project 2: The form sends data to a server      (backend API) ← Python + FastAPI
Project 3: The server saves data to a database  (CRUD)        ← SQLite
```

---

## Table of Contents

1. [What the 3 documents require](#1-what-the-3-documents-require)
2. [Project 1 — Is Positivus suitable?](#2-project-1--is-positivus-suitable-yes)
3. [The key insight — your forms are the hook](#3-the-key-insight--your-forms-are-the-hook)
4. [Project 2 — Backend API with FastAPI (deep explanation)](#4-project-2--backend-api-with-fastapi)
5. [Project 3 — Database Integration (deep explanation)](#5-project-3--database-integration)
6. [How the website talks to the backend (fetch)](#6-how-the-website-talks-to-the-backend--fetch)
7. [Final folder structure](#7-final-folder-structure--one-project-three-submissions)
8. [Your 3-day plan](#8-your-3-day-plan-deadline-25th)
9. [Answers to your specific worries](#9-answers-to-your-specific-worries)
10. [What happens next](#10-what-happens-next)

---

## 1. What the 3 documents require

### Project 1 — Responsive Frontend Interface
- **Goal:** Create a responsive frontend interface for a simple web application.
- **Key Requirements:**
  - Use HTML, CSS, and basic JavaScript
  - Responsive layout for different screen sizes
  - Clean and user-friendly UI
- **From the slides:** semantic HTML5 (`<header> <nav> <main> <footer>`), mobile-first, CSS Grid + Flexbox, breakpoints at **768px (tablet)** and **1024px (desktop)**.
- **Key Skills:** Frontend development, responsive design, UI basics.

### Project 2 — Backend API Development
- **Goal:** Develop a simple backend API to handle application logic.
- **Key Requirements:**
  - Create API endpoints (GET / POST)
  - Handle user input and responses
  - Validate basic data
- **Key Skills:** Backend development, server-side logic, API concepts.

### Project 3 — Database Integration
- **Goal:** Connect the backend with a database to store and retrieve data.
- **Key Requirements:**
  - Design a simple database schema
  - Perform basic CRUD operations (Create, Read, Update, Delete)
  - Ensure proper data handling
- **Key Skills:** Databases, CRUD operations, data storage.

---

## 2. Project 1 — Is Positivus suitable? YES.

Your Positivus website meets **every single** Project 1 requirement, and exceeds most of them.

| Requirement | Positivus Status |
|---|---|
| HTML, CSS, basic JS | ✅ `index.html`, `style.css`, `script.js` |
| Responsive layout | ✅ breakpoints at 360 / 480 / 768 / 1024 / 1280 / 1536 / 1920 / 2560 px |
| Clean, user-friendly UI | ✅ matches the Figma design |
| Semantic HTML5 | ✅ `<header> <nav> <main> <section> <footer>` |
| Mobile-first / Grid / Flexbox | ✅ used throughout |
| Interactivity (JavaScript) | ✅ hamburger menu, accordion, testimonial slider, scroll-spy, forms |

**Conclusion: Project 1 is effectively DONE.**
Submit these files: `index.html` + `style.css` + `script.js` + `assets/` folder.

---

## 3. The key insight — your forms are the hook

Your Positivus site already contains **two forms** that are perfect for Projects 2 and 3:

1. **Contact form** (Contact Us section): Name, Email, Message, and a "Say Hi / Get a Quote" radio button.
2. **Newsletter form** (footer): Email → "Subscribe" button.

**The problem right now:** your `script.js` *pretends* the form works but throws the data away.

```js
// Your CURRENT code (simplified) — it LIES to the user:
submitBtn.textContent = 'Message Sent! ✓';   // shows success...
contactForm.reset();                          // ...but the data is THROWN AWAY
```

The message is never sent anywhere, because there is no server to receive it.

**That gap is EXACTLY what Projects 2 and 3 fill.** This gives you a clean, real-world full-stack story:

```
Project 1: The form exists and looks good            (frontend)   ✅ DONE
Project 2: The form sends data to a FastAPI server   (backend)    → API logic
Project 3: The server saves that data to a database  (CRUD)       → persistence
```

---

## 4. Project 2 — Backend API with FastAPI

### 4.1 What is a "backend"?

Right now your website is **frontend only** (just what the user sees in the browser).

A **backend** is a separate program running on a server that:
1. **Listens** for incoming requests (e.g. "here is a new contact message").
2. **Processes** them (validates: is the email real? is the name filled in?).
3. **Responds** (sends back "OK, saved!" or "Error: bad email").
4. *(In Project 3)* **Stores** the data so it survives forever.

**Restaurant analogy:**
- **Frontend** = the dining room (what customers see → your Positivus UI)
- **Backend / API** = the kitchen (receives orders, processes them) ← Project 2
- **Database** = the pantry / storage (ingredients kept long-term) ← Project 3

### 4.2 What is FastAPI?

**FastAPI** is a Python library for building backends (APIs). You write simple Python functions, and FastAPI turns them into web "endpoints" that your website can talk to.

Here is the entire concept in ~10 lines:

```python
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()

# This describes what a valid contact message looks like:
class ContactMessage(BaseModel):
    name: str
    email: EmailStr        # <-- auto-validates it's a real email format
    message: str

# This is an ENDPOINT — a "door" the website can knock on:
@app.post("/api/contact")
def receive_contact(data: ContactMessage):
    # If we reach here, the data was already validated automatically.
    print("New message from:", data.name, data.email)
    return {"status": "success", "message": "Thanks, we got it!"}
```

**What FastAPI does for you automatically:**
- `@app.post("/api/contact")` → creates a POST endpoint at that URL.
- `data: ContactMessage` → **validates the input**. If the email is `"hello"` instead of `"hello@x.com"`, FastAPI **automatically rejects it with a 422 error**. You write zero validation code. *(This satisfies the "validate basic data" requirement for free.)*
- `return {...}` → FastAPI converts your Python dictionary into **JSON** and sends it back to the browser.

That single `EmailStr` line already covers a chunk of the Project 2 requirements.

### 4.3 GET vs POST (the document requires BOTH)

These are **HTTP methods** — the *type* of request being made:

| Method | Meaning | Your Positivus use |
|---|---|---|
| **POST** | "Here is NEW data, please save it" | Submitting the contact / newsletter form |
| **GET** | "Please GIVE me existing data" | Loading the list of all messages received |

**The endpoints you will build:**

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/contact` | Receive contact form (name, email, message, type) + validate |
| `POST` | `/api/subscribe` | Receive newsletter email + validate |
| `GET`  | `/api/contacts` | Return all submitted messages (your "inbox") |
| `GET`  | `/api/subscribers` | Return all newsletter subscribers |
| `GET`  | `/api/health` | Simple "server is alive" status check |

You will have **both GET and POST**, exactly as the document asks. ✅

### 4.4 Free testing page

When you run FastAPI, it automatically generates a **test page** at:

```
http://127.0.0.1:8000/docs
```

This page lets you click buttons to test every endpoint — perfect for your demo video or screenshots for submission.

---

## 5. Project 3 — Database Integration

### 5.1 Why you need a database

In Project 2, the data arrives at FastAPI but **disappears when you restart the program** (it only lives in memory/RAM temporarily).

**Project 3 makes the data permanent** by adding a database.

### 5.2 Recommended database: SQLite

**SQLite** is the best choice for your deadline because:
- It lives in a **single file** (`positivus.db`) — nothing to install.
- **No separate server** to run or configure.
- It is **built into Python** already.
- The schema/code is nearly identical if you later upgrade to PostgreSQL/MySQL.

### 5.3 The schema (table design — a Project 3 requirement)

A "schema" is simply the layout of your tables: which columns exist and what type of data each holds.

**Table: `contacts`**

```
┌────┬─────────┬──────────────────┬─────────────┬──────────────┬────────────┐
│ id │  name   │      email       │   message   │ contact_type │ created_at │
├────┼─────────┼──────────────────┼─────────────┼──────────────┼────────────┤
│ 1  │ Ali     │ ali@gmail.com    │ Need SEO…   │ getQuote     │ 2026-06-23 │
│ 2  │ Sara    │ sara@xyz.com     │ Say hi!     │ sayHi        │ 2026-06-23 │
└────┴─────────┴──────────────────┴─────────────┴──────────────┴────────────┘
```

**Table: `subscribers`**

```
┌────┬──────────────────┬────────────┐
│ id │      email       │ created_at │
├────┼──────────────────┼────────────┤
│ 1  │ ali@gmail.com    │ 2026-06-23 │
└────┴──────────────────┴────────────┘
```

| Column | Meaning |
|---|---|
| `id` | Unique number for each row (Primary Key, auto-increments) |
| `name` | Visitor's name (contacts only) |
| `email` | Visitor's email |
| `message` | The message text (contacts only) |
| `contact_type` | "sayHi" or "getQuote" (from the radio button) |
| `created_at` | Date/time the row was saved (automatic) |

### 5.4 CRUD operations (the core Project 3 requirement)

**CRUD** = the 4 things you can do with stored data:

| Letter | Operation | What it does | In Positivus |
|---|---|---|---|
| **C** | Create | Insert a new row | Visitor submits the contact form |
| **R** | Read | Fetch existing rows | `GET /api/contacts` shows your inbox |
| **U** | Update | Change a row | Mark a message as "read" / "responded" |
| **D** | Delete | Remove a row | Delete a spam message |

### 5.5 How little code it takes

In Project 2 your endpoint just received the data. In Project 3 you add **one line** to save it:

```python
@app.post("/api/contact")
def receive_contact(data: ContactMessage):
    save_to_database(data)        # <-- Project 3 adds this: CRUD "Create"
    return {"status": "success"}
```

---

## 6. How the website talks to the backend — `fetch()`

This is the **bridge** between your Positivus frontend and the FastAPI backend.

JavaScript has a built-in function called `fetch()` that sends data from the browser to your server. I will **replace the fake success code** in your `script.js` with a real call:

```js
// NEW code — actually sends the data to FastAPI:
const response = await fetch("http://127.0.0.1:8000/api/contact", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    name: nameInput.value,
    email: emailInput.value,
    message: messageInput.value
  })
});

const result = await response.json();   // FastAPI's reply

if (response.ok) {
  submitBtn.textContent = "Message Sent! ✓";          // NOW it's TRUE!
} else {
  submitBtn.textContent = "Please check your email";  // validation failed
}
```

### The full round-trip when someone clicks "Send Message"

```
1. User fills the form, clicks "Send Message"
2. script.js fetch() ──── POST /api/contact ────►  FastAPI
                          {name, email, message}      │
3.                                           validates the data
4.                                           saves it to the database (Project 3)
5. script.js  ◄──── {"status":"success"} ───────────┘
6. The UI shows a REAL "Message Sent ✓"
```

Now the success message is **honest** — the data really arrived and was stored.

---

## 7. Final folder structure — one project, three submissions

```
Positivus/
├── index.html   ┐
├── style.css    ├─ PROJECT 1 (frontend)  ✅ already done
├── script.js    ┘   (I add fetch() calls here for Project 2)
├── assets/
└── backend/                               ← everything new lives here
    ├── main.py          FastAPI app + endpoints       → Project 2
    ├── models.py        Pydantic validation models    → Project 2
    ├── database.py      SQLite connection + schema     → Project 3
    ├── crud.py          Create / Read / Update / Delete → Project 3
    └── requirements.txt Python dependencies list
```

### How to run the backend (one command)

```bash
# 1. Install the dependencies (one time):
pip install fastapi uvicorn

# 2. Start the server:
uvicorn main:app --reload

# 3. Open the auto-generated test page in your browser:
http://127.0.0.1:8000/docs
```

---

## 8. Your 3-day plan (deadline 25th)

> Today is the **22nd**. You have comfortable buffer — the backend is smaller than the frontend you already finished.

| Day | Task | Deliverable |
|---|---|---|
| **22nd (today)** | Submit Project 1 (already done). Set up FastAPI + the 2 POST endpoints + wire `script.js` `fetch()` | **Project 2 ready** |
| **23rd** | Add SQLite + the 2 tables + CRUD endpoints, save form data, add GET list endpoints | **Project 3 ready** |
| **24th** | Test everything end-to-end, write a short README for each project, record/screenshot demos | Polish |
| **25th** | Submit all three projects | 🎓 Certificate |

---

## 9. Answers to your specific worries

| Your Question | Answer |
|---|---|
| Do I need a separate website? | **No.** Same Positivus site; you just add a `backend/` folder. |
| How does the backend connect to the website? | Through `fetch()` calls in your existing `script.js` that hit FastAPI URLs. |
| What is the backend used for? | Making your Contact + Newsletter forms actually receive, validate, and store real submissions. |
| Can all 3 projects be done with Positivus? | **Yes.** They form one clean story: form (P1) → API receives it (P2) → database saves it (P3). |
| What data is stored for Project 3? | Contact messages (name, email, message, type) and newsletter subscribers (email). |
| Will I finish before the 25th? | Very achievable. P2 + P3 together are smaller than your finished frontend. |

---

## 10. What happens next

When you are ready, I will:
1. Create the whole `backend/` folder (FastAPI + SQLite + CRUD for **both** Contact and Newsletter forms — that is what you chose).
2. Wire your **existing** Positivus forms to it using `fetch()`.
3. **Not break** any of your Project-1 files, so your frontend submission stays clean.
4. Give you simple run/test instructions and a short README for each project submission.

> Just say **"build it"** and I will start.

---

*This guide was generated to summarize the full plan so you can read it comfortably outside the terminal. Nothing here has changed any of your code yet — it is explanation only.*
