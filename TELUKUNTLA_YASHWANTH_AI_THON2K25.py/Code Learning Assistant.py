from flask import Flask, request, jsonify
import ast
import uuid
import random
import subprocess
import os

app = Flask(__name__)

# --- Simulated Tutorials Database ---
TUTORIALS = [
    {"id": "1", "title": "Python Basics", "content": "Learn variables, data types, and basic syntax."},
    {"id": "2", "title": "Control Flow", "content": "Learn if-else, loops, and logical operators."},
    {"id": "3", "title": "Functions", "content": "Learn how to define and use functions in Python."}
]

# --- Endpoint: Get Tutorials ---
@app.route("/tutorials", methods=["GET"])
def get_tutorials():
    return jsonify({"tutorials": TUTORIALS})

# --- Endpoint: Code Analysis ---
@app.route("/analyze", methods=["POST"])
def analyze_code():
    data = request.get_json()
    code = data.get("code", "")
    try:
        tree = ast.parse(code)
        analysis = {
            "num_functions": len([n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]),
            "num_classes": len([n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]),
            "num_imports": len([n for n in ast.walk(tree) if isinstance(n, ast.Import)]),
            "num_assignments": len([n for n in ast.walk(tree) if isinstance(n, ast.Assign)]),
        }
        return jsonify({"analysis": analysis})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# --- Endpoint: Error Detection & Debugging Suggestions ---
@app.route("/lint", methods=["POST"])
def lint_code():
    data = request.get_json()
    code = data.get("code", "")
    filename = f"temp_{uuid.uuid4().hex}.py"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(code)
    try:
        result = subprocess.run(
            ["pylint", filename, "--disable=all", "--enable=E,W"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=10
        )
        output = result.stdout
        suggestions = []
        for line in output.splitlines():
            if ": " in line:
                suggestions.append(line)
        os.remove(filename)
        return jsonify({"suggestions": suggestions})
    except Exception as e:
        os.remove(filename)
        return jsonify({"error": str(e)}), 500

# --- Endpoint: Auto-Generate Coding Exercises ---
EXERCISES = [
    {"id": "ex1", "prompt": "Write a function to reverse a string."},
    {"id": "ex2", "prompt": "Write a program to find the factorial of a number."},
    {"id": "ex3", "prompt": "Write a function to check if a list is sorted."}
]

@app.route("/exercise", methods=["GET"])
def get_exercise():
    exercise = random.choice(EXERCISES)
    return jsonify({"exercise": exercise})

# --- Main Entry Point ---
if __name__ == "__main__":
    app.run(debug=True)