# =============================================================================
# Dockerfile — for deploying the Positivus API as a Hugging Face "Docker" Space
# =============================================================================
# This file is ONLY used by Hugging Face (and anyone running `docker build`).
# It does NOT affect running the app locally with `uvicorn main:app --reload`.
#
# Hugging Face Spaces serve the app on port 7860, so that is what we expose and
# what uvicorn binds to here. Locally you keep using port 8000 as before.
# -----------------------------------------------------------------------------

FROM python:3.11-slim

# Run as a non-root user (Hugging Face recommends uid 1000). This also makes the
# app directory writable so SQLite can create positivus.db next to the code.
RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

WORKDIR /app

# Install dependencies first (better build caching).
COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy the rest of the backend code.
COPY --chown=user . .

# Hugging Face expects the app on port 7860.
EXPOSE 7860

# Start the API. 0.0.0.0 makes it reachable from outside the container.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]
