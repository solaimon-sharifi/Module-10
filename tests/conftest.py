"""Minimal conftest to avoid loading legacy fixtures."""
import os

# Default to local Postgres for integration tests if not set
os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres",
)
