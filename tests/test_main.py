
from app.main import get_message, get_status


def test_get_message():
    assert get_message() == "Hello! My CI/CD pipeline works."


def test_get_status():
    assert get_status() == "Application is running"
