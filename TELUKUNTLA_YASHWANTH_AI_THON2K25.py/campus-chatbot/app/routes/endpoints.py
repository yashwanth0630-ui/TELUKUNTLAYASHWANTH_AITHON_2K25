from flask import Blueprint, request, jsonify
from app.chatbot.logic import campus_chatbot

endpoints = Blueprint('endpoints', __name__)

@endpoints.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_query = data.get('query', '')
    response = campus_chatbot(user_query)
    return jsonify({"response": response})

@endpoints.route('/info/<category>', methods=['GET'])
def info(category):
    category = category.lower()
    if category in campus_db:
        return jsonify({category: campus_db[category]})
    return jsonify({"error": "Category not found"}), 404