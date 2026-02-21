from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

questions = [
    {"id": 1, "text": "You enjoy social gatherings."},
    {"id": 2, "text": "You prefer working alone."},
    {"id": 3, "text": "You like being the center of attention."}
]

leaderboard = []

@app.route("/")
def home():
    return "Backend Running ✅"

@app.route("/questions", methods=["GET"])
def get_questions():
    return jsonify(questions)

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    name = data.get("name", "Anonymous")
    answers = data.get("answers", {})

    score = 0

    for value in answers.values():
        if value == "A":
            score += 2
        elif value == "B":
            score += 1

    if score <= 4:
        result = "Introvert 🧠"
    elif score <= 6:
        result = "Ambivert ⚖️"
    else:
        result = "Extrovert 🎉"

    leaderboard.append({"name": name, "result": result})

    return jsonify({"result": result})

@app.route("/leaderboard", methods=["GET"])
def get_leaderboard():
    return jsonify(leaderboard)

if __name__ == "__main__":
    print("Starting server...")
    app.run(host="127.0.0.1", port=5000, debug=True)
