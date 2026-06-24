"""
Pydantic models for the Positivus API (Project 2).

These models define the *shape* of the data each endpoint accepts and they
validate it automatically. If incoming JSON does not match (e.g. a malformed
email), FastAPI rejects the request with a 422 error before our code runs.
"""

from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class ContactMessage(BaseModel):
    """Payload for the Contact form (Contact Us section)."""

    name: str = Field(default="", max_length=100)
    email: EmailStr                       # auto-rejects invalid emails (HTTP 422)
    message: str = Field(default="", max_length=2000)
    contactType: Literal["sayHi", "getQuote"] = "sayHi"


class Subscriber(BaseModel):
    """Payload for the Newsletter form (footer)."""

    email: EmailStr
