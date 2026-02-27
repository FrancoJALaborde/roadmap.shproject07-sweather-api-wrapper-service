"""
Service for fetching weather data from third-party API.
"""

import os
import requests
from typing import Dict

def fetch_weather_from_api(city_code: str) -> Dict:
    """
    Fetches weather data from Visual Crossing API.

    Args:
        city_code (str): The city code or name to fetch weather for.

    Returns:
        dict: Weather data as returned by the API.

    Raises:
        Exception: If the API key is missing, the request fails, or the response is invalid.
    """
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        print("ERROR: WEATHER_API_KEY is not set in environment variables.")
        raise Exception("WEATHER_API_KEY is not set in environment variables.")

    url = (
        f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/"
        f"{city_code}?key={api_key}&unitGroup=metric"
    )
    print(f"[DEBUG] Requesting weather data from: {url}")

    try:
        response = requests.get(url, timeout=10)
        print(f"[DEBUG] Response status code: {response.status_code}")
        print(f"[DEBUG] Response text: {response.text[:500]}")  # Print first 500 chars for brevity

        if response.status_code != 200:
            # Try to extract error message from response
            try:
                error_info = response.json()
                error_message = error_info.get("message", response.text)
            except Exception:
                error_message = response.text
            raise Exception(f"Failed to fetch weather data: {error_message}")

        data = response.json()
        return data

    except requests.RequestException as req_err:
        print(f"[ERROR] RequestException: {req_err}")
        raise Exception(f"Error connecting to weather API: {req_err}")

    except Exception as e:
        print(f"[ERROR] General Exception: {e}")
        raise
