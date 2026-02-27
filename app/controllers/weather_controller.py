"""
Controller for weather API endpoints.
"""

import json
from flask import Response
from app.services.weather_service import fetch_weather_from_api

def get_weather(city_code: str):
    """
    Gets weather data for a city (pretty JSON for browser).
    """
    try:
        weather_data = fetch_weather_from_api(city_code)
        response_json = json.dumps(weather_data, indent=4, ensure_ascii=False)
        return Response(response_json, mimetype='application/json')
    except Exception as e:
        error_json = json.dumps({"error": str(e)}, indent=4)
        return Response(error_json, mimetype='application/json', status=500)
