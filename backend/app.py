from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

quizzes = []

@app.route('/api/quizzes', methods=['GET'])
def get_quizzes():
    return jsonify(quizzes)

@app.route('/api/quizzes', methods=['POST'])
def add_quiz():
    data = request.json
    quizzes.append(data)
    return jsonify({'message': 'Quiz added successfully!'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
