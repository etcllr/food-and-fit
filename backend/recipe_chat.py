import anthropic
import json
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

SYSTEM_PROMPT = """Tu es un nutritionniste expert et chef cuisinier pour l'application Food&Fit.
Tu aides les sportifs à manger sainement en fonction de leurs objectifs.
Quand tu génères ou modifies une recette, tu réponds UNIQUEMENT en JSON valide 
avec le schéma habituel. Pour les questions générales, tu réponds en texte normal.
Tu réponds toujours en français."""


def extract_json(text: str) -> dict | None:
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1]).strip()

    try:
        data = json.loads(text)
        # Normalisation défensive des clés connues
        if "title" in data and "name" not in data:
            data["name"] = data.pop("title")
        return data
    except json.JSONDecodeError as e:
        print(f"[WARN] Impossible de parser le JSON : {e}")
        print(f"[WARN] Réponse brute : {text[:200]}...")
        return None


def chat_with_context(conversation_history: list, user_message: str) -> tuple[str, list]:
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=conversation_history
    )

    response = message.content[0].text

    conversation_history.append({
        "role": "assistant",
        "content": response
    })

    return response, conversation_history


if __name__ == "__main__":
    history = []

    print("=== Tour 1 : Génération initiale ===")
    response, history = chat_with_context(
        history,
        """Génère une recette post-entraînement avec poulet, riz et brocoli pour 600 kcal.
Réponds UNIQUEMENT avec ce JSON exact, sans modifier les noms des clés :
{
    "name": "nom de la recette ici",
    "meal_type": "déjeuner post-entraînement",
    "prep_time_minutes": 25,
    "ingredients": [
        {"name": "ingrédient", "quantity": "120", "unit": "g"}
    ],
    "steps": ["étape 1", "étape 2"],
    "nutrition": {
        "calories": 600,
        "proteins_g": 35,
        "carbs_g": 65,
        "fats_g": 14
    },
    "sport_note": "conseil nutritionnel ici"
}"""
    )
    recette = extract_json(response)
    if recette:
        print(f"Recette : {recette['name']}")
        print(f"Calories : {recette['nutrition']['calories']} kcal\n")

    print("=== Tour 2 : Modification (je n'aime pas le brocoli) ===")
    response, history = chat_with_context(
        history,
        "Je n'aime pas le brocoli, remplace-le par des courgettes et ajuste les valeurs nutritionnelles."
    )
    recette_modifiee = extract_json(response)
    if recette_modifiee:
        print(f"Recette : {recette_modifiee['name']}")
        print(f"Calories : {recette_modifiee['nutrition']['calories']} kcal\n")

    print("=== Tour 3 : Contrainte supplémentaire ===")
    response, history = chat_with_context(
        history,
        "Je m'entraîne dans 2h, adapte les quantités pour que ce soit plus léger, autour de 450 kcal."
    )
    recette_legere = extract_json(response)
    if recette_legere:
        print(f"Recette : {recette_legere['name']}")
        print(f"Calories : {recette_legere['nutrition']['calories']} kcal")
        print(f"\nHistorique conservé : {len(history)} messages")
