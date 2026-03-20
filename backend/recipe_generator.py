import anthropic
import json
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def generate_recipe(ingredients: list[str], calories_target: int, meal_type: str) -> dict:
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        system="""Tu es un nutritionniste expert et chef cuisinier.
        Tu génères des recettes saines, équilibrées et adaptées aux objectifs sportifs.
        Tu réponds UNIQUEMENT en JSON valide, sans texte avant ni après, sans balises markdown.
        Respecte exactement le schéma demandé.""",
        messages=[
            {
                "role": "user",
                "content": f"""Génère une recette avec les contraintes suivantes :
                - Ingrédients disponibles : {', '.join(ingredients)}
                - Calories cibles : {calories_target} kcal
                - Type de repas : {meal_type}

                Réponds avec ce schéma JSON exact :
                {{
                    "name": "nom de la recette",
                    "meal_type": "type de repas",
                    "prep_time_minutes": 0,
                    "ingredients": [
                        {{"name": "ingrédient", "quantity": "quantité", "unit": "unité"}}
                    ],
                    "steps": ["étape 1", "étape 2"],
                    "nutrition": {{
                        "calories": 0,
                        "proteins_g": 0,
                        "carbs_g": 0,
                        "fats_g": 0
                    }},
                    "sport_note": "conseil nutritionnel lié au sport"
                }}"""
            }
        ]
    )

    raw = message.content[0].text
    return json.loads(raw)


if __name__ == "__main__":
    recette = generate_recipe(
        ingredients=["poulet", "riz", "brocoli", "huile d'olive"],
        calories_target=600,
        meal_type="déjeuner post-entraînement"
    )

    print(json.dumps(recette, indent=2, ensure_ascii=False))
    print(f"\n--- Accès direct aux données ---")
    print(f"Recette : {recette['name']}")
    print(f"Calories : {recette['nutrition']['calories']} kcal")
    print(f"Protéines : {recette['nutrition']['proteins_g']}g")
    print(f"Nb d'ingrédients : {len(recette['ingredients'])}")