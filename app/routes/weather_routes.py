"""
Weather API routes.
"""

from flask import Blueprint
from app.controllers.weather_controller import get_weather

weather_bp = Blueprint('weather', __name__)

@weather_bp.route('/weather/<city_code>', methods=['GET'])
def weather(city_code):
    """
    GET /weather/<city_code>
    """
    return get_weather(city_code)
