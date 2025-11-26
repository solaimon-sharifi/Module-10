import os
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

# Ensure DATABASE_URL is set for integration test (defaults to local Postgres)
os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres",
)

from app.main import app  # noqa: E402


def _db_available() -> bool:
    try:
        eng = create_engine(os.environ["DATABASE_URL"], pool_pre_ping=True, future=True)
        with eng.connect() as conn:
            conn.execute("SELECT 1")
        return True
    except Exception:
        return False


db_ok = _db_available()
client = TestClient(app) if db_ok else None


@pytest.mark.skipif(not db_ok, reason="Postgres not available for integration test")
def test_create_user_and_duplicate():
    unique = uuid4().hex[:10]
    payload = {
        "username": f"user_{unique}",
        "email": f"user_{unique}@example.com",
        "password": "password123",
    }

    # Create user
    r = client.post("/users/", json=payload)
    assert r.status_code == 201, r.text
    data = r.json()
    assert "id" in data
    assert data["username"] == payload["username"]
    assert data["email"] == payload["email"]
    assert "password" not in data

    # Duplicate by username
    dup_username_payload = {
        "username": payload["username"],
        "email": f"new_{unique}@example.com",
        "password": "password123",
    }
    r2 = client.post("/users/", json=dup_username_payload)
    assert r2.status_code == 400
    assert "username" in r2.json()["detail"].lower()

    # Duplicate by email
    dup_email_payload = {
        "username": f"new_{unique}",
        "email": payload["email"],
        "password": "password123",
    }
    r3 = client.post("/users/", json=dup_email_payload)
    assert r3.status_code == 400
    assert "email" in r3.json()["detail"].lower()
