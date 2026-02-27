"""
Unit tests for the Weather API Flask application.
"""

import os
import pytest
from flask.testing import FlaskClient
from typing import Generator
from app.app import create_app
from dotenv import load_dotenv
load_dotenv()

@pytest.fixture(scope="module")
def client() -> Generator[FlaskClient, None, None]:
    """
    Pytest fixture to create a Flask test client for the app.
    """
    # Set up environment variables for testing
    os.environ["WEATHER_API_KEY"] = os.getenv("WEATHER_API_KEY")
    os.environ["PORT"] = "5000"

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

def test_weather_success(client: FlaskClient) -> None:
    """
    Test the /api/weather/<city_code> endpoint with a valid city.
    """
    response = client.get("/api/weather/argentina")
    assert response.status_code == 200, "Expected status code 200 for valid city"
    data = response.get_json()
    assert "source" in data, "Response should contain 'source'"
    assert data["source"] == "api", "Source should be 'api'"
    assert "data" in data, "Response should contain 'data'"
    assert "address" in data["data"], "Data should contain 'address'"
    assert "days" in data["data"], "Data should contain 'days'"
    assert isinstance(data["data"]["days"], list), "'days' should be a list"

def test_weather_invalid_city(client: FlaskClient) -> None:
    """
    Test the /api/weather/<city_code> endpoint with an invalid city.
    """
    response = client.get("/api/weather/invalidcitynamethatdoesnotexist")
    # The API may return 500 or 200 with an error message, depending on implementation
    assert response.status_code in (200, 500), "Expected status code 200 or 500 for invalid city"
    data = response.get_json()
    # Should contain an error message if city is invalid
    assert "error" in data or "data" in data, "Response should contain 'error' or 'data'"

def test_weather_missing_city(client: FlaskClient) -> None:
    """
    Test the /api/weather endpoint without a city code (should return 404).
    """
    response = client.get("/api/weather/")
    assert response.status_code == 404, "Expected status code 404 for missing city code"

def test_method_not_allowed(client: FlaskClient) -> None:
    """
    Test the /api/weather/<city_code> endpoint with an unsupported HTTP method.
    """
    response = client.post("/api/weather/argentina")
    assert response.status_code == 405, "Expected status code 405 for POST method"
