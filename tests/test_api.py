from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_api_returns_score():
    response = client().post(
        "/api/scan",
        json={"resume": "Python SQL Excel", "job": "Python SQL Tableau"},
    )
    data = response.get_json()
    assert response.status_code == 200
    assert data["percent"] == 67
    assert data["matched"] == ["Python", "SQL"]
    assert data["missing"] == ["Tableau"]


def test_api_rejects_missing_job():
    response = client().post("/api/scan", json={"resume": "Python"})
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_api_rejects_missing_resume():
    response = client().post("/api/scan", json={"job": "Python"})
    assert response.status_code == 400
    assert "error" in response.get_json()