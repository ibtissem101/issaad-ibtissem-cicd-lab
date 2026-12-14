import app as flask_app


def test_home_route(monkeypatch):
    monkeypatch.setattr(
        flask_app.cache,
        "incr",
        lambda key: 1
    )

    client = flask_app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello Unknown Student!" in response.data
    assert b"visited 1 times" in response.data
