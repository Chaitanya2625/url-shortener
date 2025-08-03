import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()

def test_shorten_and_redirect(client):
    # Valid URL shortening
    response = client.post('/shorten', json={"url": "https://example.com"})
    assert response.status_code == 201
    short_code = response.get_json()["short_code"]

    # Redirect works
    redirect_response = client.get(f'/{short_code}', follow_redirects=False)
    assert redirect_response.status_code == 302

def test_invalid_url(client):
    response = client.post('/shorten', json={"url": "invalid"})
    assert response.status_code == 400
    assert "error" in response.get_json()

def test_analytics(client):
    shorten_resp = client.post('/shorten', json={"url": "https://example.com"})
    code = shorten_resp.get_json()["short_code"]
    client.get(f'/{code}')
    analytics_resp = client.get(f'/analytics/{code}')
    data = analytics_resp.get_json()
    assert "hits" in data and data["hits"] >= 1
