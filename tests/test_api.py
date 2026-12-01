"""Automated tests. Run with:  pytest -v"""
import os
import tempfile

import pytest
from fastapi.testclient import TestClient

# Use a throwaway database so real data is never touched.
_tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
_tmp.close()
os.environ["TICKETS_DB"] = _tmp.name

from app.main import app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def new(client, priority="High", email="anita@example.com"):
    return client.post("/tickets", json={
        "customer_name": "Anita Kumar", "email": email,
        "subject": "Unable to log in",
        "description": "Password reset link is not working.",
        "priority": priority})


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_create_and_get(client):
    r = new(client)
    assert r.status_code == 201
    body = r.json()
    assert body["ticket_id"].startswith("TCK-")
    assert body["status"] == "Open"
    g = client.get(f"/tickets/{body['ticket_id']}")
    assert g.status_code == 200 and g.json() == body


def test_invalid_email_and_priority_and_missing(client):
    bad = {"customer_name": "A", "email": "not-an-email", "subject": "s",
           "description": "d", "priority": "High"}
    assert client.post("/tickets", json=bad).status_code == 422
    bad.update(email="a@example.com", priority="Urgent")
    assert client.post("/tickets", json=bad).status_code == 422
    assert client.post("/tickets", json={"subject": "x"}).status_code == 422


def test_not_found(client):
    assert client.get("/tickets/TCK-9999").status_code == 404
    assert client.patch("/tickets/TCK-9999", json={"status": "Resolved"}).status_code == 404


def test_update_and_invalid_update(client):
    tid = new(client, "Low").json()["ticket_id"]
    r = client.patch(f"/tickets/{tid}", json={"status": "In Progress", "priority": "High"})
    assert r.status_code == 200
    assert r.json()["status"] == "In Progress" and r.json()["priority"] == "High"
    assert client.patch(f"/tickets/{tid}", json={"status": "Closed"}).status_code == 422
    assert client.patch(f"/tickets/{tid}", json={}).status_code == 422


def test_filters_search_and_summary(client):
    new(client, "Medium", "bob@example.com")
    assert all(t["priority"] == "Medium"
               for t in client.get("/tickets?priority=Medium").json())
    assert all(t["email"] == "bob@example.com"
               for t in client.get("/tickets?email=bob@example.com").json())
    assert client.get("/tickets?status=Bad").status_code == 422
    s = client.get("/reports/summary").json()
    assert s["total_tickets"] == s["open"] + s["in_progress"] + s["resolved"]
