---
title: Positivus API
emoji: 🚀
colorFrom: green
colorTo: gray
sdk: docker
app_port: 7860
pinned: false
license: mit
---

# Positivus API — Backend (Hugging Face Space)

FastAPI + SQLite backend for the **Positivus** landing page
(DecodeLabs Full Stack Internship — Project 3).

This Space is deployed as a **Docker** Space. Hugging Face builds the
`Dockerfile` and serves the app on port **7860** (see the `app_port` field
above). Running locally is unchanged — use `uvicorn main:app --reload`.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `POST`   | `/api/contact`          | Create a contact submission |
| `GET`    | `/api/contacts`         | List all contacts |
| `PUT`    | `/api/contacts/{id}`    | Update a contact |
| `DELETE` | `/api/contacts/{id}`    | Delete a contact |
| `POST`   | `/api/subscribe`        | Create a subscriber |
| `GET`    | `/api/subscribers`      | List all subscribers |
| `DELETE` | `/api/subscribers/{id}` | Delete a subscriber |
| `GET`    | `/api/health`           | Health check |

Interactive docs: open `/docs` on the Space URL.

## Data persistence

By default the SQLite file (`positivus.db`) is created next to the code. On the
**free** Hugging Face tier this storage is **ephemeral** — it is wiped when the
Space rebuilds or restarts.

To keep data permanently, enable the Space's **persistent storage** and set an
environment variable (Space → Settings → Variables and secrets):

```
DB_PATH = /data/positivus.db
```

The backend reads `DB_PATH` automatically; if it is not set, the local default
is used. No code changes are required.
