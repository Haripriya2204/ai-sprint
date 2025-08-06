import pytest
from backend.app import app

def test_status_endpoint():
    with app.test_client() as client:
        response = client.get('/status')
        assert response.status_code == 200
        data = response.get_json()
        assert 'deployment' in data