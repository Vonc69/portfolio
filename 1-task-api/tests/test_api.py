import os
import sys

os.environ["DATABASE_URL"] = "sqlite:///./test_tasks.db"
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import pytest
from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


def test_create_and_get():
    r = client.post("/tasks", json={"title": "Write docs", "priority": 1})
    assert r.status_code == 201
    tid = r.json()["id"]
    assert client.get(f"/tasks/{tid}").json()["title"] == "Write docs"


def test_validation():
    assert client.post("/tasks", json={"title": ""}).status_code == 422
    assert client.post("/tasks", json={"title": "x", "priority": 9}).status_code == 422


def test_filter_search_and_order():
    client.post("/tasks", json={"title": "low", "priority": 3})
    client.post("/tasks", json={"title": "urgent bug", "priority": 1})
    titles = [t["title"] for t in client.get("/tasks").json()]
    assert titles == ["urgent bug", "low"]
    assert len(client.get("/tasks?search=bug").json()) == 1


def test_update_and_delete():
    tid = client.post("/tasks", json={"title": "a"}).json()["id"]
    assert client.patch(f"/tasks/{tid}", json={"done": True}).json()["done"] is True
    assert len(client.get("/tasks?done=true").json()) == 1
    assert client.delete(f"/tasks/{tid}").status_code == 204
    assert client.get(f"/tasks/{tid}").status_code == 404
