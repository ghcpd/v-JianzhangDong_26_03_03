import os
from app.core.config import get_settings


def test_settings_load():
    os.environ["admin_email"] = "admin@example.com"
    settings = get_settings()
    assert settings.admin_email == "admin@example.com"