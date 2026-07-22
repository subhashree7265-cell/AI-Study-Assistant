from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Allow frontend connection
CORS(app)


@app.route("/")
def home():
    return "AI Study Assistant Backend Running"


@app.route("/ask", methods=["POST"])
def ask_ai():

    data = request.json
    question = data["question"].lower()

    if "machine learning" in question:
        answer = (
            "Machine Learning is a branch of Artificial Intelligence "
            "that allows computers to learn from data and improve "
            "their performance without being explicitly programmed."
        )

    elif "artificial intelligence" in question or "ai" in question:
        answer = (
            "Artificial Intelligence (AI) is a technology that enables "
            "machines to perform tasks that normally require human "
            "intelligence, such as learning, reasoning, and problem solving."
        )

    elif "cloud computing" in question or "cloud" in question:
        answer = (
            "Cloud Computing provides access to computing resources "
            "such as servers, storage, and applications through the internet. "
            "It helps users access services anytime and from anywhere."
        )

    elif "python" in question:
        answer = (
            "Python is a popular programming language used for web "
            "development, Data Science, Artificial Intelligence, "
            "Machine Learning, and automation."
        )

    elif "generative ai" in question:
        answer = (
            "Generative AI is a type of Artificial Intelligence that can "
            "create new content such as text, images, code, and other "
            "data by learning patterns from existing information."
        )

    else:
        answer = (
            "I am your AI Study Assistant. "
            "Please ask questions related to AI, Machine Learning, "
            "Cloud Computing, Python, or Data Science."
        )

    return jsonify({
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)