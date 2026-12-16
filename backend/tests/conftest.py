import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

for key in ("DB_ADDR", "DB_USER", "DB_PASSWORD", "DB_NAME"):
    os.environ[key] = "test"

from user_backend.__main__ import app
from user_backend.db import session
from user_backend.models.base import Base


@pytest.fixture
def client(monkeypatch):
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    monkeypatch.setattr(session, "_session", sessionmaker(bind=engine))
    try:
        with TestClient(app) as client:
            yield client
    finally:
        engine.dispose()
