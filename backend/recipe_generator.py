import anthropic
import json
from dotenv import load_dotenv
from utils import extract_json, RECIPE_SYSTEM_PROMPT, FEW_SHOT_EXAMPLE

load_dotenv()

client = anthropic.Anthropic()

def generate_recipe(ingredients: list[str], calories_target: int, meal_type: str) -> dict:
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        system=RECIPE_SYSTEM_PROMPT,
        messages=[
            *FEW_SHOT_EXAMPLE,  # On injecte l'exemple avant la vraie demande
            {
                "role": "user",
                "content": f"""
<context>
    <user_profile>
        <goal>préparation course 10km en moins de 55 minutes</goal>
        <current_level>coureur intermédiaire, 5 mois de pratique</current_level>
        <available_ingredients>{', '.join(ingredients)}</available_ingredients>
    </user_profile>
    <constraints>
        <calories_target>{calories_target}</calories_target>
        <meal_type>{meal_type}</meal_type>
        <prep_time_max>30 minutes</prep_time_max>
    </constraints>
</context>
<task>
    Génère une recette adaptée à ce profil sportif précis.
    Tiens compte de l'objectif course pour adapter les macros.
    Réponds avec le schéma JSON exact défini dans tes instructions.
</task>
"""
            }
        ]
    )
    raw = message.content[0].text
    return extract_json(raw)


if __name__ == "__main__":
    recette = generate_recipe(
        ingredients=["poulet", "riz", "brocoli", "huile d'olive"],
        calories_target=600,
        meal_type="déjeuner post-entraînement"
    )

    if recette:
        print(json.dumps(recette, indent=2, ensure_ascii=False))
        print(f"\n--- Accès direct ---")
        print(f"Recette : {recette['name']}")
        print(f"Calories : {recette['nutrition']['calories']} kcal")