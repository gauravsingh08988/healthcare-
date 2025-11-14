# chatbot/response_engine.py
import random

class ResponseEngine:
    def __init__(self, knowledge_base):
        self.kb = knowledge_base

    def generate_response(self, intent, symptoms):
        if intent == "greeting":
            return random.choice([
                "Hello! I’m your AI healthcare assistant. Please describe your symptoms.",
                "Hi there! How are you feeling today?",
                "Hey! I can help assess your health. What’s bothering you?"
            ])

        elif intent == "symptom_report" and symptoms:
            possible_conditions = set()
            for s in symptoms:
                possible_conditions.update(self.kb.get(s, []))

            if possible_conditions:
                return (
                    f"Based on your symptoms ({', '.join(symptoms)}), "
                    f"you may be experiencing one of: {', '.join(possible_conditions)}. "
                    f"I recommend monitoring your symptoms and consulting a doctor if they persist."
                )
            else:
                return "I couldn't match your symptoms to known conditions. Please describe in more detail."

        else:
            return random.choice([
                "I’m here to help with health-related queries. Could you tell me your symptoms?",
                "Can you describe what you're feeling physically?",
                "Please mention your main symptom (like fever, headache, or fatigue)."
            ])
