"""
CRUD operations for the Positivus API (Project 3).

CRUD = the four things you can do with stored data:

    C — Create   (INSERT a new )
    R — Read     (SELECT existing rows)
    U — Update   (UPDATE a row)
    D — Delete   (DELETE a row)
row
Every function here uses **parameterized SQL** (the ``?`` placeholders) instead
of string-formatting values into the query. This is the correct, safe way to
talk to a database — it prevents SQL-injection attacks.
"""

from database import get_conn

# ---------------------------------------------------------------------------
# CONTACTS  —  full CRUD (Create, Read, Update, Delete)
# ---------------------------------------------------------------------------


def create_contact(name: str, email: str, message: str, contact_type: str) -> int:
    """CREATE: insert a new contact submission. Returns the new row's id."""
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO contacts (name, email, message, contact_type) VALUES (?, ?, ?, ?)",
        (name, email, message, contact_type),
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def get_contacts() -> list[dict]:
    """READ: return every contact submission, newest first."""
    conn = get_conn()
    rows = conn.execute("SELECT * FROM contacts ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_contact(contact_id: int) -> dict | None:
    """READ (one): return a single contact by id, or ``None`` if not found."""
    conn = get_conn()
    row = conn.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def update_contact(contact_id: int, name: str, email: str, message: str, contact_type: str) -> bool:
    """UPDATE: overwrite a contact's fields. Returns True if a row changed."""
    conn = get_conn()
    cur = conn.execute(
        "UPDATE contacts SET name = ?, email = ?, message = ?, contact_type = ? WHERE id = ?",
        (name, email, message, contact_type, contact_id),
    )
    conn.commit()
    changed = cur.rowcount > 0
    conn.close()
    return changed


def delete_contact(contact_id: int) -> bool:
    """DELETE: remove a contact by id. Returns True if a row was deleted."""
    conn = get_conn()
    cur = conn.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted


# ---------------------------------------------------------------------------
# SUBSCRIBERS  —  Create, Read, Delete
# ---------------------------------------------------------------------------


def create_subscriber(email: str) -> int | None:
    """CREATE: add a newsletter subscriber.

    Returns the new id, or ``None`` if that email is already subscribed
    (the ``UNIQUE`` constraint on the column stops duplicates).
    """
    conn = get_conn()
    try:
        cur = conn.execute("INSERT INTO subscribers (email) VALUES (?)", (email,))
        conn.commit()
        new_id = cur.lastrowid
    except Exception:
        # IntegrityError -> duplicate email. Treat as "already subscribed".
        new_id = None
    finally:
        conn.close()
    return new_id


def get_subscribers() -> list[dict]:
    """READ: return every newsletter subscriber, newest first."""
    conn = get_conn()
    rows = conn.execute("SELECT * FROM subscribers ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_subscriber(subscriber_id: int) -> bool:
    """DELETE: remove a subscriber by id. Returns True if a row was deleted."""
    conn = get_conn()
    cur = conn.execute("DELETE FROM subscribers WHERE id = ?", (subscriber_id,))
    conn.commit()
    deleted = cur.rowcount > 0
    conn.close()
    return deleted
