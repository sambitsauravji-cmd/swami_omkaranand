from app.config.settings import settings

API = settings.API_V1_PREFIX


def test_application_initialization(client):
    from app.main import app

    assert app.title == settings.APP_NAME
    paths = client.get("/openapi.json").json()["paths"]
    assert "/" in paths
    assert f"{API}/health" in paths
    assert f"{API}/health/database" in paths


def test_root_endpoint(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"message": "Spiritual Guru Platform API", "status": "running"}


def test_health_endpoint(client):
    r = client.get(f"{API}/health")
    assert r.status_code == 200
    assert r.json() == {"status": "healthy"}


def test_swagger_and_redoc_available(client):
    assert client.get("/docs").status_code == 200
    assert client.get("/redoc").status_code == 200


def test_unknown_route_returns_json_404(client):
    r = client.get("/does-not-exist")
    assert r.status_code == 404
    assert r.json()["status"] == "error"


def test_database_endpoint_with_real_test_database(db_client):
    r = db_client.get(f"{API}/health/database")
    assert r.status_code == 200
    assert r.json() == {"status": "connected", "database": "postgresql"}


def test_database_endpoint_when_database_unreachable(unreachable_db_client):
    r = unreachable_db_client.get(f"{API}/health/database")
    assert r.status_code == 503
    body = r.json()
    assert body == {"status": "unavailable", "database": "postgresql"}
    # No credentials / internals leaked
    assert "nopass" not in r.text and "127.0.0.1" not in r.text
