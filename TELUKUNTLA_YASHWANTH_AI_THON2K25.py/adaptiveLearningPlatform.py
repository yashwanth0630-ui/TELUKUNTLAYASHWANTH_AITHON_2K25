from flask import Flask, request, jsonify
import pandas as pd
import uuid
from sklearn.cluster import KMeans
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- Simulated Databases ---
documents = {}
students_progress = {}

# --- Document Upload & Parsing ---
@app.route('/upload', methods=['POST'])
def upload_document():
    file = request.files['file']
    student_id = request.form.get('student_id', str(uuid.uuid4()))
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    # Simple text parsing
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    documents[file.filename] = content
    return jsonify({'message': 'Document uploaded', 'student_id': student_id})

# --- Automated Quiz Generation ---
def generate_quiz(text, num_questions=3):
    # Simple keyword-based questions
    sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 20]
    questions = []
    for i, s in enumerate(sentences[:num_questions]):
        questions.append({
            'question': f"What is the main idea of: '{s[:50]}...'",
            'answer': s
        })
    return questions

@app.route('/quiz/<doc_name>', methods=['GET'])
def quiz(doc_name):
    text = documents.get(doc_name)
    if not text:
        return jsonify({'error': 'Document not found'}), 404
    quiz = generate_quiz(text)
    return jsonify({'quiz': quiz})

# --- Student Progress Analytics ---
@app.route('/progress/<student_id>', methods=['GET', 'POST'])
def progress(student_id):
    if request.method == 'POST':
        data = request.get_json()
        students_progress.setdefault(student_id, []).append(data)
        return jsonify({'message': 'Progress updated'})
    # Analytics: summarize scores
    progress = students_progress.get(student_id, [])
    if not progress:
        return jsonify({'message': 'No progress found'})
    df = pd.DataFrame(progress)
    summary = df.describe().to_dict()
    return jsonify({'analytics': summary})

# --- Personalized Study Recommendations ---
def recommend_study(student_id):
    # Cluster students by average score
    all_progress = [pd.DataFrame(v) for v in students_progress.values() if v]
    if not all_progress:
        return ["Review uploaded materials."]
    scores = [df['score'].mean() if 'score' in df else 0 for df in all_progress]
    X = pd.DataFrame({'score': scores})
    kmeans = KMeans(n_clusters=2, n_init=10).fit(X)
    idx = list(students_progress.keys()).index(student_id)
    cluster = kmeans.labels_[idx]
    if cluster == 0:
        return ["Focus on basics.", "Revise previous quizzes."]
    else:
        return ["Try advanced topics.", "Attempt more quizzes."]

@app.route('/recommend/<student_id>', methods=['GET'])
def recommend(student_id):
    recs = recommend_study(student_id)
    return jsonify({'recommendations': recs})

# --- Main Entry Point ---
if __name__ == '__main__':
    app.run(debug=True)