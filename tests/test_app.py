from app import app


def test_health_returns_ok():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index_reports_pod_and_version():
    data = app.test_client().get("/").get_json()
    assert "pod" in data
    assert "version" in data