from app import app

client = app.test_client()


def test_weather_api():

    response = client.get(
        "/weather?city=bangalore"
    )

    assert response.status_code == 200