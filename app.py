"""
API endpoints for integration with web or mobile platforms.
Use FastAPI or Flask to create production-ready APIs.
"""

from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/status")
def status():
    return jsonify({"status": "API is running!"})

if __name__ == "__main__":
    app.run(port=5001, debug=True)
