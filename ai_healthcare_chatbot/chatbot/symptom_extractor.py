# chatbot/symptom_extractor.py
import re
import json

class SymptomExtractor:
    def __init__(self, knowledge_base_path):
        with open(knowledge_base_path, 'r') as f:
            self.knowledge_base = json.load(f)

    def extract_symptoms(self, text):
        text = text.lower()
        detected = []
        for symptom in self.knowledge_base.keys():
            pattern = r'\b' + re.escape(symptom) + r'\b'
            if re.search(pattern, text):
                detected.append(symptom)
        return detected
