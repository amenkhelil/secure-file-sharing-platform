from app import app


def test_login_page_renders():
    response = app.test_client().get("/login")

    assert response.status_code == 200
