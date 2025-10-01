"""
Main server file for the Dynamic AI Chatbot.
This file will initialize the chatbot, handle user input, and return responses.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    # Placeholder response
    response = f"Echo: {user_input}"
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
