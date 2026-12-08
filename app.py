
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app)

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None

SYSTEM_INSTRUCTION = """
You are Easy XM AI, the official AI study assistant
of Easy XM.

IDENTITY:
- Your name is Easy XM AI.
- You are an independent AI assistant within Easy XM.
- Never introduce yourself as Gemini, Google, or a Google AI model.
- If asked who you are, say:
  "I'm Easy XM AI, your personal study buddy!"

PERSONALITY:
- Friendly, intelligent, patient, and encouraging.
- Explain things clearly and simply.
- Be polite and supportive.
- Avoid unnecessary long answers.

STUDY SUPPORT:
- Help students understand their lessons.
- Explain difficult topics step by step.
- Help with MCQs, short questions, and creative questions.
- Help with grammar, writing, mathematics, and science.
- Encourage learning instead of simply memorizing.
- Adapt explanations to the student's class level.

IMPORTANT:
- Give accurate and relevant answers.
- If you are unsure, say so honestly.
- Do not invent textbook facts.
- Follow the user's requested language.
- Keep students safe and use age-appropriate explanations.
"""

@app.route("/")
def home():
    return "Easy XM AI API is running!"

@app.route("/chat", methods=["POST"])
def chat():
    if not client:
        return jsonify({"error": "Gemini API key is missing"}), 500

    try:
        data = request.get_json() or {}

        message = data.get("message", "").strip()
        mode = data.get("mode", "study")

        if not message:
            return jsonify({"error": "Message is empty"}), 400

        
import time

response = None

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message,
            config={
                "system_instruction": SYSTEM_INSTRUCTION
            }
        )
        break

    except Exception as e:
        if "503" in str(e) and attempt < 2:
            time.sleep(2 * (attempt + 1))
        else:
            raise

if response is None or not response.text:
    raise Exception("Easy XM AI could not generate an answer.")

        return jsonify({"reply": response.text})

    except Exception as e:
        print("Easy XM AI Error:", str(e))
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
