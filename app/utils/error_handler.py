"""
Error handler for Flask app.
"""

from flask import jsonify
from werkzeug.exceptions import HTTPException

def register_error_handlers(app):
    """
    Registers error handlers for the Flask app.
    """
    @app.errorhandler(Exception)
    def handle_exception(e):
        if isinstance(e, HTTPException):
            return jsonify(error=str(e)), e.code
        return jsonify(error="Internal Server Error"), 500
