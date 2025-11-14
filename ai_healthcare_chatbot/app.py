# app.py
from flask import Flask, render_template, request, jsonify
from chatbot.intent_classifier import IntentClassifier
from chatbot.symptom_extractor import SymptomExtractor
from chatbot.response_engine import ResponseEngine
import json

app = Flask(__name__)

# Load components
intent_classifier = IntentClassifier()
symptom_extractor = SymptomExtractor("chatbot/knowledge_base.json")
with open("chatbot/knowledge_base.json", "r") as f:
    kb = json.load(f)
response_engine = ResponseEngine(kb)

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_msg = request.json.get("message")
    intent = intent_classifier.predict_intent(user_msg)
    symptoms = symptom_extractor.extract_symptoms(user_msg)
    bot_reply = response_engine.generate_response(intent, symptoms)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
