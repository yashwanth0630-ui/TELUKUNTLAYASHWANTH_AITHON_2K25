from flask import Flask, request, jsonify

app = Flask(__name__)

# --- Simulated Campus Database ---
campus_db = {
    "schedules": {
        "Monday": "Classes: 9am-5pm, Seminar: 2pm, Sports: 5pm",
        "Tuesday": "Classes: 9am-4pm, Workshop: 3pm, Library: 8am-8pm",
        "Wednesday": "Classes: 10am-5pm, Guest Lecture: 1pm",
    },
    "facilities": {
        "gym": "Open 6am-10pm. Location: Sports Complex.",
        "library": "Open 8am-8pm. Location: Main Building.",
        "cafeteria": "Open 7am-9pm. Location: Food Court.",
    },
    "dining": {
        "cafeteria": "Menu: Indian, Chinese, Continental. Specials: Pasta on Wednesdays.",
        "food court": "Multiple stalls: Pizza, Burgers, Salads.",
    },
    "library_services": {
        "membership": "Register at the front desk with student ID.",
        "book_issue": "Max 3 books for 2 weeks. Renew online.",
        "study_rooms": "Book via library portal or at reception.",
    },
    "administration": {
        "admissions": "Contact: admissions@campus.edu, Office: Admin Block.",
        "fees": "Pay online via student portal or at Accounts Office.",
        "certificates": "Apply at Admin Block, Room 101.",
    }
}

# --- Basic Conversational AI Logic ---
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

# --- Flask Endpoints ---
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_query = data.get('query', '')
    response = campus_chatbot(user_query)
    return jsonify({"response": response})

@app.route('/info/<category>', methods=['GET'])
def info(category):
    category = category.lower()
    if category in campus_db:
        return jsonify({category: campus_db[category]})
    return jsonify({"error": "Category not found"}), 404

# --- Main Entry Point ---
if __name__ == '__main__':
    app.run(debug=True)

