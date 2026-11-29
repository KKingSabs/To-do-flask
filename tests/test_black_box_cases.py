import pytest
from app import app
from db import init_db


@pytest.fixture
def bb_client(tmp_path):
    app.config.update(TESTING=True, DB_NAME=str(tmp_path / "bb.sqlite"))
    init_db(app.config["DB_NAME"])
    with app.test_client() as test_client:
        yield test_client


@pytest.mark.parametrize("title,expected", [("x", 201), ("x" * 100, 201), ("x" * 101, 400)])
def test_bb_03_04_05_title_boundaries(bb_client, title, expected):
    assert bb_client.post("/api/tasks", json={"title": title}).status_code == expected


def test_bb_01_valid_create_and_list(bb_client):
    assert bb_client.post("/api/tasks", json={"title": "Review", "status": "pending"}).status_code == 201
    tasks = bb_client.get("/api/tasks").json
    assert len(tasks) == 1 and tasks[0]["status"] == "pending"


def test_bb_02_whitespace_title_rejected(bb_client):
    response = bb_client.post("/api/tasks", json={"title": "   "})
    assert response.status_code == 400 and bb_client.get("/api/tasks").json == []


def test_bb_06_invalid_status_rejected(bb_client):
    response = bb_client.post("/api/tasks", json={"title": "Task", "status": "blocked"})
    assert response.status_code == 400


def test_bb_07_update_valid_task(bb_client):
    bb_client.post("/api/tasks", json={"title": "Old"})
    assert bb_client.put("/api/tasks/1", json={"title": "Updated", "status": "completed"}).status_code == 200
    assert bb_client.get("/api/tasks/1").json["title"] == "Updated"


def test_bb_08_pending_to_completed(bb_client):
    bb_client.post("/api/tasks", json={"title": "State"})
    assert bb_client.put("/api/tasks/1", json={"status": "completed"}).status_code == 200
    assert bb_client.get("/api/tasks/1").json["status"] == "completed"


def test_bb_09_completed_to_pending(bb_client):
    bb_client.post("/api/tasks", json={"title": "State", "status": "completed"})
    assert bb_client.put("/api/tasks/1", json={"status": "pending"}).status_code == 200
    assert bb_client.get("/api/tasks/1").json["status"] == "pending"


def test_bb_10_end_to_end_api_lifecycle(bb_client):
    assert bb_client.post("/api/tasks", json={"title": "Submit assignment"}).status_code == 201
    assert bb_client.put("/api/tasks/1", json={"title": "Submit revised assignment"}).status_code == 200
    assert bb_client.put("/api/tasks/1", json={"status": "completed"}).status_code == 200
    assert bb_client.delete("/api/tasks/1").status_code == 200
    assert bb_client.get("/api/tasks/1").status_code == 404


def test_bb_11_web_form_and_edit_scenario(bb_client):
    assert bb_client.post("/add-task", data={"title": "Web task", "due_date": "2026-12-31"}).status_code == 302
    assert bb_client.post("/tasks/1/edit", data={"title": "Edited web task", "status": "pending"}).status_code == 302
    assert b"Edited web task" in bb_client.get("/tasks").data


def test_bb_12_missing_id_returns_404(bb_client):
    for response in (bb_client.get("/api/tasks/9999"), bb_client.put("/api/tasks/9999", json={"status": "pending"}), bb_client.delete("/api/tasks/9999")):
        assert response.status_code == 404


def test_bb_13_non_object_payload_rejected(bb_client):
    response = bb_client.post("/api/tasks", json=[])
    assert response.status_code == 400 and "error" in response.json


def test_bb_14_repeated_delete_is_not_found(bb_client):
    bb_client.post("/api/tasks", json={"title": "Delete"})
    assert bb_client.delete("/api/tasks/1").status_code == 200
    assert bb_client.delete("/api/tasks/1").status_code == 404
