from flask import Flask, request, jsonify
from threading import Thread
from .nlp import analyze_text_in_telugu

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    result = analyze_text_in_telugu(data['telugu_text'])
    return jsonify({'result': result})

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})

if __name__ == "__main__":
    app.run(port=5001, debug=True)
