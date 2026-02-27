from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend Running"

@app.route("/generate-lesson", methods=["POST"])
def generate_lesson():
    data = request.json
    return jsonify({
        "overview": "Test Overview",
        "objectives": ["Objective 1", "Objective 2"],
        "materials": ["Book", "Board"],
        "time_breakdown": {
            "introduction": "5 mins",
            "concept_teaching": "15 mins",
            "activity": "10 mins",
            "assessment": "5 mins",
            "recap": "5 mins"
        },
        "procedure": "This is a test procedure.",
        "activity": "Test classroom activity.",
        "quiz": [
            {
                "question": "Sample question?",
                "options": ["A", "B", "C", "D"],
                "correct_answer": "A"
            }
        ],
        "homework": "Complete exercise 1."
    })

if __name__ == "__main__":
    app.run(debug=True)