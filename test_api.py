from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base, get_db
from main import app
import pytest

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def test_crud_flow():
    response_target = client.post("/targets/", json={"name": "API de Pagamentos", "url_or_ip": "10.0.0.1"})
    assert response_target.status_code == 201
    target_id = response_target.json()["id"]

    response_finding = client.post("/findings/", json={
        "title": "SQL Injection",
        "severity": "CRITICAL",
        "target_id": target_id
    })
    assert response_finding.status_code == 201
    finding_id = response_finding.json()["id"]

    response_get = client.get("/findings/")
    assert response_get.status_code == 200

    response_patch = client.patch(f"/findings/{finding_id}?new_severity=HIGH")
    assert response_patch.status_code == 200