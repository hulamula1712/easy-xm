
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None

@app.route("/")
def home():
    return "Easy XM Gemini API is running!"

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "Gemini API key is missing"}), 500

    try:
        data = request.get_json()
        message = data.get("message", "")

        if not message:
            return jsonify({"error": "Message is empty"}), 400

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message
        )

        return jsonify({"reply": response.text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

