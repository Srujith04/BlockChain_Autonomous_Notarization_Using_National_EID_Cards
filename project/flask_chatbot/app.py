from flask import Flask, request, jsonify, render_template
from flask_cors import CORS  # Import the CORS module
from chatbot_logic import generate_reply

app = Flask(__name__)

# Enable CORS for all routes
CORS(app)

@app.route("/chatbot")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message")
    if not user_msg:
        return jsonify({"reply": "Error: No message provided!"}), 400
    reply = generate_reply(user_msg)
    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)
