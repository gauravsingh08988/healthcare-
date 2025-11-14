# chatbot/intent_classifier.py
class IntentClassifier:
    def __init__(self):
        # no heavy models, just keyword-based classification
        self.greetings = ["hello", "hi", "hey", "good morning", "good evening"]
        self.symptom_keywords = [
            "fever", "cough", "pain", "tired", "ache", "sore", "fatigue",
            "headache", "chills", "vomit", "nausea", "dizzy", "sneeze", "cold"
        ]

    def predict_intent(self, text):
        text = text.lower()
        if any(word in text for word in self.greetings):
            return "greeting"
        elif any(symptom in text for symptom in self.symptom_keywords):
            return "symptom_report"
        elif "thank" in text:
            return "thanks"
        else:
            return "unknown"
