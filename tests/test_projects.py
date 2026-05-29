from fastapi.testclient import TestClient


def test_create_project(client: TestClient) -> None:
    response = client.post(
        "/projects/",
        data={"name": "My Project", "description": "A test project"},
    )
    assert response.status_code == 200
    assert "My Project" in response.text


def test_list_projects(client: TestClient) -> None:
    response = client.get("/projects/")
    assert response.status_code == 200
