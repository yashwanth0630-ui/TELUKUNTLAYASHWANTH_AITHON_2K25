from flask import jsonify
from app.database.campus_db import campus_db

def campus_chatbot(query):
    query = query.lower()
    # Schedules
    for day in campus_db["schedules"]:
        if day.lower() in query or "schedule" in query:
            return campus_db["schedules"][day]
    # Facilities
    for facility in campus_db["facilities"]:
        if facility in query or "facility" in query:
            return campus_db["facilities"][facility]
    # Dining
    for place in campus_db["dining"]:
        if place in query or "dining" in query or "food" in query:
            return campus_db["dining"][place]
    # Library Services
    for service in campus_db["library_services"]:
        if service in query or "library" in query:
            return campus_db["library_services"][service]
    # Administration
    for admin in campus_db["administration"]:
        if admin in query or "admin" in query or "procedure" in query:
            return campus_db["administration"][admin]
    # Default fallback
    return "Sorry, I couldn't find information for your query. Please specify your question about schedules, facilities, dining, library, or administration."