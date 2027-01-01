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
    listing = client.get('/').text
    for name in ('Iron Harbor', 'The Lowlands', 'Industrial Heartland'):
        assert name in listing
    for level, name in enumerate(['Dover', 'Sea Lion', 'France', 'Harbor', 'Lowlands', 'Heartland'], 1):
        assert f'data-level="{level}"><span>0{level} </span>{name}' in page.text
    assert 'Iron Harbor' in page.text
    assert 'const embedded={};' not in page.text
    assert client.get(base + '?fleet').content == page.content


def test_coastwatch_level_links():
    page = client.get(base).content
    for link, query in [('1', ''), ('2', '?fleet'), ('3', '?france'), ('4', '?harbor'),
                        ('5', '?lowlands'), ('6', '?heartland')]:
        destination = base + query
        if query:
            for path in (base.rstrip('/') + query, destination + '=', destination + '&via=lab'):
                assert str(client.get(path).url) == 'http://testserver' + destination
        for path in (link, link + '/', '?level=' + link):
            response = client.get(base + path)
            assert response.status_code == 200
            assert str(response.url) == 'http://testserver' + destination
            assert response.content == page
    assert client.get(base + '7').status_code == 404
    assert client.get(base + '?level=0').status_code == 404
    assert client.get(base.rstrip('/') + '?fleet').url.query == b'fleet'
