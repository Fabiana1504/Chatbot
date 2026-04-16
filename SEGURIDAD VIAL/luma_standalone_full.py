import json
import re
import unicodedata
from difflib import SequenceMatcher

DATA = r"""{
  "chatbot": "LUMA",
  "knowledge_base": {
    "señales_de_transito": [
      {
        "patterns": [
          "alto",
          "pare",
          "señal de alto",
          "que significa alto"
        ],
        "answer": "La señal ALTO obliga a detener completamente el vehículo antes de continuar."
      },
      {
        "patterns": [
          "ceda",
          "ceda el paso",
          "que significa ceda",
          "prioridad en ceda"
        ],
        "answer": "Debes reducir la velocidad y dar prioridad a otros vehículos o peatones antes de avanzar."
      },
      {
        "patterns": [
          "prohibido estacionar",
          "no estacionar",
          "señal de parqueo prohibido",
          "puedo estacionar aqui"
        ],
        "answer": "La señal de prohibido estacionar indica que no puedes dejar el vehículo detenido en ese lugar."
      },
      {
        "patterns": [
          "limite de velocidad",
          "velocidad maxima",
          "señal velocidad",
          "numero en circulo"
        ],
        "answer": "La señal de límite de velocidad indica la velocidad máxima permitida en esa vía y debe respetarse siempre."
      },
      {
        "patterns": [
          "curva adelante",
          "señal preventiva curva",
          "curva peligrosa",
          "viene curva"
        ],
        "answer": "Esta señal advierte una curva próxima. Debes disminuir la velocidad y mantener el control del vehículo."
      }
    ],
    "prioridad_de_paso": [
      {
        "patterns": [
          "rotonda",
          "quien pasa primero en rotonda",
          "prioridad rotonda",
          "como entrar rotonda"
        ],
        "answer": "Tienen prioridad los vehículos que ya circulan dentro de la rotonda. Antes de ingresar, debes observar y ceder el paso."
      },
      {
        "patterns": [
          "peaton prioridad",
          "paso peatonal",
          "zebra",
          "cruce peatonal"
        ],
        "answer": "Los peatones tienen prioridad en las zonas de paso. El conductor debe reducir la velocidad y detenerse si es necesario."
      },
      {
        "patterns": [
          "ambulancia prioridad",
          "vehiculo emergencia",
          "bomberos prioridad",
          "patrulla con sirena"
        ],
        "answer": "Los vehículos de emergencia que llevan sus señales luminosas o sonoras activadas tienen prioridad de paso."
      },
      {
        "patterns": [
          "interseccion sin señales",
          "quien pasa primero esquina",
          "cruce sin semaforo",
          "prioridad interseccion"
        ],
        "answer": "En una intersección sin señalización, debes actuar con precaución, observar a los demás usuarios de la vía y ceder el paso cuando corresponda para evitar accidentes."
      },
      {
        "patterns": [
          "salir parqueo",
          "vehiculo saliendo estacionamiento",
          "prioridad al salir",
          "salida de cochera"
        ],
        "answer": "Cuando sales de un estacionamiento, cochera o propiedad privada, debes ceder el paso a los vehículos y peatones que ya circulan por la vía pública."
      }
    ],
    "normas_de_circulacion": [
      {
        "patterns": [
          "uso de luces",
          "luces de noche",
          "cuando encender luces",
          "sin luces"
        ],
        "answer": "Debes usar las luces entre las 6:00 p.m. y las 6:00 a.m., y también cuando haya poca visibilidad por lluvia, neblina u otras condiciones adversas."
      },
      {
        "patterns": [
          "cinturon obligatorio",
          "usar cinturon",
          "seguridad en carro",
          "cinturon"
        ],
        "answer": "El cinturón de seguridad es obligatorio para los ocupantes del vehículo y ayuda a reducir lesiones graves en caso de accidente."
      },
      {
        "patterns": [
          "celular manejando",
          "usar telefono conduciendo",
          "puedo textear manejando",
          "telefono al volante"
        ],
        "answer": "No debes usar el celular mientras conduces, excepto si cuentas con sistema de manos libres. Distraerte al volante aumenta el riesgo de accidente."
      },
      {
        "patterns": [
          "cambio de carril",
          "pasar de carril",
          "como cambiar carril",
          "maniobra carril"
        ],
        "answer": "Para cambiar de carril debes señalizar con anticipación, revisar los espejos y hacerlo solo cuando la maniobra sea segura."
      },
      {
        "patterns": [
          "adelantar vehiculo",
          "rebasar carro",
          "cuando adelantar",
          "pasar otro carro"
        ],
        "answer": "Solo debes adelantar cuando esté permitido, haya buena visibilidad y no pongas en peligro a otros usuarios de la vía."
      }
    ],
    "limites_de_velocidad": [
      {
        "patterns": [
          "zona urbana",
          "velocidad ciudad",
          "maximo ciudad",
          "limite urbano"
        ],
        "answer": "En zona urbana, la velocidad máxima general es de 50 km/h."
      },
      {
        "patterns": [
          "escuela velocidad",
          "zona escolar",
          "centro educativo",
          "velocidad escuela"
        ],
        "answer": "Cerca de centros educativos, hospitales y lugares con concentración de personas, la velocidad máxima es de 25 km/h."
      },
      {
        "patterns": [
          "autopista velocidad",
          "maximo autopista",
          "velocidad carretera",
          "limite autopista"
        ],
        "answer": "En el material de estudio se indica que en autopista la velocidad mínima es de 50 km/h y la máxima es de 60 km/h, salvo disposición oficial distinta."
      },
      {
        "patterns": [
          "manejar rapido",
          "exceso velocidad",
          "ir muy rapido",
          "multa velocidad"
        ],
        "answer": "Conducir con exceso de velocidad aumenta el riesgo de accidentes y puede ocasionar sanciones graves, porque reduce el tiempo de reacción del conductor."
      },
      {
        "patterns": [
          "velocidad minima",
          "muy lento manejando",
          "conducir lento",
          "minimo permitido"
        ],
        "answer": "Circular demasiado lento también puede afectar el flujo vehicular y generar peligro si entorpece la circulación normal de la vía."
      }
    ],
    "conduccion_defensiva": [
      {
        "patterns": [
          "que es conduccion defensiva",
          "manejo defensivo",
          "como prevenir accidentes",
          "conducir seguro"
        ],
        "answer": "La conducción defensiva consiste en conducir con precaución, anticipando riesgos y tomando decisiones seguras para prevenir accidentes."
      },
      {
        "patterns": [
          "distancia segura",
          "seguir carro adelante",
          "espacio entre carros",
          "evitar choque"
        ],
        "answer": "Debes mantener una distancia prudente con el vehículo de adelante para tener tiempo suficiente de reaccionar ante cualquier frenado o imprevisto."
      },
      {
        "patterns": [
          "lluvia manejar",
          "conducir mojado",
          "manejar con lluvia",
          "pavimento resbaloso"
        ],
        "answer": "Cuando conduces con lluvia debes reducir la velocidad, aumentar la distancia de seguimiento y usar las luces si la visibilidad disminuye."
      },
      {
        "patterns": [
          "curva segura",
          "manejar en curva",
          "como tomar curva",
          "entrar curva"
        ],
        "answer": "Para tomar una curva con seguridad debes reducir la velocidad antes de entrar, no adelantar y mantener el control del vehículo durante toda la maniobra."
      },
      {
        "patterns": [
          "fatiga conduciendo",
          "cansado manejando",
          "sueño al volante",
          "manejar cansado"
        ],
        "answer": "Si sientes cansancio o sueño al conducir, lo más seguro es detenerte y descansar antes de continuar, ya que la fatiga disminuye tu capacidad de reacción."
      }
    ],
    "seguridad_vial": [
      {
        "patterns": [
          "seguridad vial",
          "que es seguridad vial",
          "para que sirve seguridad vial",
          "evitar accidentes"
        ],
        "answer": "La seguridad vial es el conjunto de acciones, normas y medidas que buscan prevenir accidentes y proteger la vida de todas las personas que usan la vía pública."
      },
      {
        "patterns": [
          "casco moto",
          "casco obligatorio",
          "seguridad motocicleta",
          "andar en moto reglas"
        ],
        "answer": "Los motociclistas y sus acompañantes deben usar casco y elementos retrorreflectivos, ya que estos aumentan la protección y la visibilidad."
      },
      {
        "patterns": [
          "niños en carro",
          "silla infantil",
          "menores en vehiculo",
          "retencion infantil"
        ],
        "answer": "Los menores deben viajar con sistema de retención infantil según su edad y estatura. Esto reduce el riesgo de lesiones graves en caso de accidente."
      },
      {
        "patterns": [
          "revision carro",
          "estado del vehiculo",
          "mantenimiento auto",
          "carro seguro"
        ],
        "answer": "Antes de conducir, es importante revisar frenos, luces, llantas, escobillas y otros elementos básicos para asegurarte de que el vehículo esté en buenas condiciones."
      },
      {
        "patterns": [
          "peatones seguridad",
          "cuidar peatones",
          "respeto peaton",
          "personas en via"
        ],
        "answer": "Debes respetar las zonas peatonales, conducir con atención y estar siempre pendiente de las personas que cruzan la vía, especialmente en zonas urbanas."
      }
    ]
  }
}"""

data = json.loads(DATA)
chatbot_name = data["chatbot"]
knowledge_base = data["knowledge_base"]


def preprocess_text(text):
    text = text.lower().strip()
    text = unicodedata.normalize("NFD", text)
    text = "".join(char for char in text if unicodedata.category(char) != "Mn")
    text = re.sub(r"[^a-z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text


def detect_intent(user_message):
    user_message = preprocess_text(user_message)
    best_category = None
    best_score = 0

    for category, entries in knowledge_base.items():
        category_score = 0

        for entry in entries:
            for pattern in entry["patterns"]:
                normalized_pattern = preprocess_text(pattern)

                if normalized_pattern in user_message or user_message in normalized_pattern:
                    category_score = max(category_score, 0.90)

                similarity = SequenceMatcher(None, user_message, normalized_pattern).ratio()
                category_score = max(category_score, similarity)

        if category_score > best_score:
            best_score = category_score
            best_category = category

    return best_category, best_score


def search_matches(user_message, category):
    user_message = preprocess_text(user_message)
    best_answer = None
    best_score = 0

    for entry in knowledge_base[category]:
        for pattern in entry["patterns"]:
            normalized_pattern = preprocess_text(pattern)
            similarity = SequenceMatcher(None, user_message, normalized_pattern).ratio()

            if normalized_pattern in user_message or user_message in normalized_pattern:
                similarity += 0.25

            if similarity > best_score:
                best_score = similarity
                best_answer = entry["answer"]

    return best_answer, best_score


def generate_final_response(user_message):
    normalized_message = preprocess_text(user_message)

    greetings = ["hola", "buenas", "buenos dias", "buenas tardes", "buenas noches"]
    farewells = ["adios", "chao", "hasta luego", "nos vemos", "bye", "salir"]

    if normalized_message in greetings:
        return (
            f"Hola, soy {chatbot_name} 🚗✨ Estoy listo para ayudarte a "
            "prepararte para el examen teórico de manejo en Costa Rica. "
            "Puedes preguntarme lo que necesites."
        )

    if normalized_message in farewells:
        return (
            "¡Excelente trabajo! 🚦 Sigue practicando y confiando en tus "
            "conocimientos. ¡Muchos éxitos en tu examen!"
        )

    category, intent_score = detect_intent(user_message)

    if not category or intent_score < 0.35:
        return (
            "No logré entender tu pregunta 😅 Intenta decirlo con otras "
            "palabras o dame más detalles para ayudarte mejor."
        )

    answer, answer_score = search_matches(user_message, category)

    if not answer or answer_score < 0.35:
        return (
            "No encontré una respuesta exacta en mi base de conocimiento. "
            "Intenta preguntarme de otra forma."
        )

    return answer


if __name__ == "__main__":
    print(f"{chatbot_name} está listo para ayudarte.")
    print("Escribe tu pregunta o escribe 'salir' para terminar.\n")

    while True:
        user_input = input("Tú: ")
        response = generate_final_response(user_input)
        print(f"{chatbot_name}: {response}\n")

        if preprocess_text(user_input) == "salir":
            break
