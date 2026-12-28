from fastapi.testclient import TestClient

from lab.app import app

client = TestClient(app)
base = '/games/coastwatch/'


def test_coastwatch_listing_and_build():
    assert f'href="{base}"' in client.get('/').text
    page = client.get(base)
    assert page.status_code == 200
    assert page.headers['content-type'].startswith('text/html')
    assert 'COASTWATCH' in page.text
    assert 'data-level="1">01 Dover' in page.text
    assert 'data-level="2">02 Sea Lion' in page.text
    assert 'const embedded={};' not in page.text
    assert client.get(base + '?fleet').content == page.content


def test_coastwatch_level_links():
    for link, destination in [('1', base), ('2', base + '?fleet')]:
        for path in (link, link + '/', '?level=' + link):
            response = client.get(base + path)
            assert response.status_code == 200
            assert str(response.url) == 'http://testserver' + destination
    assert client.get(base + '3').status_code == 404
    assert client.get(base + '?level=0').status_code == 404
    assert client.get(base.rstrip('/') + '?fleet').url.query == b'fleet'
