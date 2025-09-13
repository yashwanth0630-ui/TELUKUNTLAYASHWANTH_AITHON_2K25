from flask import Blueprint

routes_bp = Blueprint('routes', __name__)

from .endpoints import *  # Import all endpoints from endpoints.py