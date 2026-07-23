from fastapi.testclient import TestClient
from app import app


def test_health():
    """Test the /health endpoint."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "checks" in data
    assert data["checks"]["status"] == "healthy"
    assert data["checks"]["database"] is True
    assert data["checks"]["cache"] is True


def test_health_with_db_failure():
    """Test the /health endpoint when database check fails."""
    import app as app_module
    
    # Mock check_db to return False
    app_module.check_db = lambda: False
    
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "degraded"
    assert data["checks"]["database"] is False
    
    # Restore original function
    app_module.check_db = lambda: True


def test_health_with_cache_failure():
    """Test the /health endpoint when cache check fails."""
    import app as app_module
    
    # Mock check_cache to return False
    app_module.check_cache = lambda: False
    
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "degraded"
    assert data["checks"]["cache"] is False
    
    # Restore original function
    app_module.check_cache = lambda: True
