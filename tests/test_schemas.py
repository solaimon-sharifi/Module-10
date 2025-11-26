import pytest
from pydantic import ValidationError

from app.schemas import UserCreate


def test_email_validation():
    with pytest.raises(ValidationError):
        UserCreate(username="user1", email="not-an-email", password="password123")


def test_password_min_length():
    with pytest.raises(ValidationError):
        UserCreate(username="user1", email="user@example.com", password="short")


def test_valid_usercreate():
    uc = UserCreate(username="validuser", email="valid@example.com", password="longenough")
    assert uc.username == "validuser"
    assert uc.email == "valid@example.com"
