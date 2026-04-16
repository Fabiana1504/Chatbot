import json
import re
import unicodedata
from difflib import SequenceMatcher


class LumaAssistant:
    def __init__(self, json_path="luma.json"):
        self.json_path = json_path
        self.data = self._load_json(json_path)
        self.chatbot_name = self.data["chatbot"]
        self.knowledge_base = self.data["knowledge_base"]

    def _load_json(self, json_path):
        with open(json_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def preprocess_text(self, text):
        text = text.lower().strip()
        text = unicodedata.normalize("NFD", text)
        text = "".join(char for char in text if unicodedata.category(char) != "Mn")
        text = re.sub(r"[^a-z0-9\s]", "", text)
        text = re.sub(r"\s+", " ", text)
        return text

    def detect_intent(self, user_message):
        user_message = self.preprocess_text(user_message)
        best_category = None
        best_score = 0

        for category, entries in self.knowledge_base.items():
            category_score = 0

            for entry in entries:
                for pattern in entry["patterns"]:
                    normalized_pattern = self.preprocess_text(pattern)

                    if normalized_pattern in user_message or user_message in normalized_pattern:
                        category_score = max(category_score, 0.90)

                    similarity = SequenceMatcher(None, user_message, normalized_pattern).ratio()
                    category_score = max(category_score, similarity)

            if category_score > best_score:
                best_score = category_score
                best_category = category

        return best_category, best_score

    def search_matches(self, user_message, category):
        user_message = self.preprocess_text(user_message)
        best_answer = None
        best_score = 0

        for entry in self.knowledge_base[category]:
            for pattern in entry["patterns"]:
                normalized_pattern = self.preprocess_text(pattern)
                similarity = SequenceMatcher(None, user_message, normalized_pattern).ratio()

                if normalized_pattern in user_message or user_message in normalized_pattern:
                    similarity += 0.25

                if similarity > best_score:
                    best_score = similarity
                    best_answer = entry["answer"]

        return best_answer, best_score

    def generate_final_response(self, user_message):
        normalized_message = self.preprocess_text(user_message)

        greetings = ["hola", "buenas", "buenos dias", "buenas tardes", "buenas noches"]
        farewells = ["adios", "chao", "hasta luego", "nos vemos", "bye", "salir"]

        if normalized_message in greetings:
            return (
                f"Hola, soy {self.chatbot_name} 🚗✨ Estoy listo para ayudarte a "
                "prepararte para el examen teórico de manejo en Costa Rica. "
                "Puedes preguntarme lo que necesites."
            )

        if normalized_message in farewells:
            return (
                "¡Excelente trabajo! 🚦 Sigue practicando y confiando en tus "
                "conocimientos. ¡Muchos éxitos en tu examen!"
            )

        category, intent_score = self.detect_intent(user_message)

        if not category or intent_score < 0.35:
            return (
                "No logré entender tu pregunta 😅 Intenta decirlo con otras "
                "palabras o dame más detalles para ayudarte mejor."
            )

        answer, answer_score = self.search_matches(user_message, category)

        if not answer or answer_score < 0.35:
            return (
                "No encontré una respuesta exacta en mi base de conocimiento. "
                "Intenta preguntarme de otra forma."
            )

        return answer


if __name__ == "__main__":
    assistant = LumaAssistant("luma.json")

    print(f"{assistant.chatbot_name} está listo para ayudarte.")
    print("Escribe tu pregunta o escribe 'salir' para terminar.\n")

    while True:
        user_input = input("Tú: ")
        response = assistant.generate_final_response(user_input)
        print(f"{assistant.chatbot_name}: {response}\n")

        if assistant.preprocess_text(user_input) == "salir":
            break
