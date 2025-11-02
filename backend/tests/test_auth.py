import os
import tempfile

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_register_and_login():
    # Use a fresh email to avoid unique constraint collisions
    email = "testuser@example.com"
    password = "s3cretpass"
    name = "Test User"

    # Register
    r = client.post("/auth/register", json={"name": name, "email": email, "password": password})
    assert r.status_code == 200
    data = r.json()
    assert data["email"] == email
    assert data["name"] == name

    # Login
    r2 = client.post("/auth/login", json={"email": email, "password": password})
    assert r2.status_code == 200
    token_resp = r2.json()
    assert "access_token" in token_resp
    assert "refresh_token" in token_resp
    assert token_resp["token_type"] == "bearer"


def test_file_upload():
    # Register and login first
    email = "testuser2@example.com"
    password = "s3cretpass"
    name = "Test User 2"

    r = client.post("/auth/register", json={"name": name, "email": email, "password": password})
    assert r.status_code == 200

    r2 = client.post("/auth/login", json={"email": email, "password": password})
    assert r2.status_code == 200
    token = r2.json()["access_token"]

    # Create a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as f:
        f.write(b"Hello, world!")
        temp_file_path = f.name

    # Upload file
    with open(temp_file_path, "rb") as f:
        files = {"file": ("test.txt", f, "text/plain")}
        headers = {"Authorization": f"Bearer {token}"}
        r3 = client.post("/files/upload", files=files, headers=headers)
        assert r3.status_code == 200
        data = r3.json()
        assert "id" in data
        assert data["file_name"] == "test.txt"
        assert data["mime_type"] == "text/plain"

    # Clean up
    os.unlink(temp_file_path)
