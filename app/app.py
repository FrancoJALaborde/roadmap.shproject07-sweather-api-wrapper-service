"""
Main Flask application entry point.
"""

import os
from flask import Flask
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from app.routes.weather_routes import weather_bp
from app.utils.error_handler import register_error_handlers

def create_app():
    """
    Creates and configures the Flask app.
    """
    app = Flask(__name__)
    # Rate limiting
    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=["100 per 15 minutes"]
    )

    # Register blueprints
    app.register_blueprint(weather_bp, url_prefix='/api')

    # Register error handlers
    register_error_handlers(app)

    return app

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    app = create_app()
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
