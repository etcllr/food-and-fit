import json

FEW_SHOT_EXAMPLE = [
    {
        "role": "user",
        "content": """
<context>
    <user_profile>
        <goal>perte de poids avant vacances d'été</goal>
        <available_ingredients>saumon, quinoa, épinards, citron, huile d'olive</available_ingredients>
    </user_profile>
    <constraints>
        <calories_target>450</calories_target>
        <meal_type>dîner léger</meal_type>
        <prep_time_max>20 minutes</prep_time_max>
    </constraints>
</context>
<task>Génère une recette adaptée. Réponds avec le schéma JSON exact.</task>
"""
    },
    {
        "role": "assistant",
        "content": """{
    "name": "Pavé de saumon quinoa épinards",
    "meal_type": "dîner léger",
    "prep_time_minutes": 20,
    "ingredients": [
        {"name": "pavé de saumon", "quantity": "130", "unit": "g"},
        {"name": "quinoa", "quantity": "60", "unit": "g"},
        {"name": "épinards frais", "quantity": "100", "unit": "g"},
        {"name": "citron", "quantity": "0.5", "unit": "pièce"},
        {"name": "huile d'olive", "quantity": "10", "unit": "ml"}
    ],
    "steps": [
        "Rincer le quinoa et le cuire 12 minutes dans 120ml d'eau salée",
        "Cuire le pavé de saumon à la poêle avec 5ml d'huile d'olive, 4 minutes par face",
        "Faire tomber les épinards 2 minutes dans la même poêle",
        "Dresser le quinoa en base, poser le saumon, ajouter les épinards",
        "Presser le demi-citron et arroser avec le reste d'huile d'olive"
    ],
    "nutrition": {
        "calories": 448,
        "proteins_g": 38,
        "carbs_g": 32,
        "fats_g": 18
    },
    "sport_note": "Déficit calorique maîtrisé avec des protéines élevées pour préserver la masse musculaire pendant la perte de poids. Les oméga-3 du saumon favorisent aussi la récupération."
}"""
    }
]

RECIPE_SCHEMA = """
{
    "name": "nom de la recette",
    "meal_type": "type de repas",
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
    "sport_note": "conseil nutritionnel lié au sport"
}
"""

RECIPE_SYSTEM_PROMPT = """Tu es un nutritionniste expert et chef cuisinier pour l'application Food&Fit.
Tu aides les sportifs à manger sainement en fonction de leurs objectifs.
Quand tu génères ou modifies une recette, tu réponds UNIQUEMENT avec le JSON exact ci-dessous, \
sans balises markdown, sans texte avant ni après, sans modifier les noms des clés :
{schema}
Pour les questions générales, tu réponds en texte normal.
Tu réponds toujours en français.""".format(schema=RECIPE_SCHEMA)


def extract_json(text: str) -> dict | None:
    """Nettoie et parse le JSON même si Claude ajoute des balises markdown."""
    text = text.strip()

    # Cas : Claude a enveloppé dans ```json ... ``` ou ``` ... ```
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