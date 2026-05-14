from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from utils.parser import extract_resume_data

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload-resume', methods=['POST'])
def upload_resume():

    if 'resume' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['resume']

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    data = extract_resume_data(filepath)

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
