# 🥗🏃 Food&Fit

> Coach IA personnel pour la nutrition, les recettes, les courses alimentaires et les programmes sportifs — propulsé par l'API Anthropic Claude.

---

## Présentation du projet

Food&Fit est une application web responsive qui accompagne les sportifs dans leur quotidien :

- **Nutrition** : génération de recettes adaptées aux objectifs, plans alimentaires hebdomadaires, listes de courses automatiques
- **Sport** : programmes d'entraînement personnalisés selon les échéances (course, prise de masse, perte de poids)
- **Objectifs** : suivi d'objectifs datés (ex: courir 10km en moins de 55min avant fin mars, perdre X kg avant l'été)
- **Intégration Strava** : récupération des activités réelles pour adapter les programmes en temps réel

L'IA (Claude d'Anthropic) agit comme un **moteur en coulisses** : elle génère du contenu structuré (JSON) consommé par l'interface, sans mode conversationnel exposé à l'utilisateur.

---

## Stack technique

| Couche | Technologie |
|--------|-------------|
| Frontend | Next.js (React) — TypeScript |
| Backend / IA | Python 3.12+ — Anthropic SDK |
| Protocole IA | Model Context Protocol (MCP) |
| Intégration externe | API Strava (OAuth2) |
| Environnement | python-dotenv |

---

## Prérequis

- **Python** 3.12 ou supérieur (testé sur 3.14.3)
- **Node.js** 18 ou supérieur (pour le frontend Next.js — Phase 5+)
- **IntelliJ IDEA Ultimate** ou tout autre IDE avec support Python
- Un compte [Anthropic Console](https://console.anthropic.com) pour obtenir une clé API
- *(Optionnel — Phase 4)* Un compte développeur [Strava](https://developers.strava.com) pour l'intégration activités

---

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/ton-username/food-and-fit.git
cd food-and-fit
```

### 2. Configurer les variables d'environnement

Crée un fichier `.env` à la racine du projet (il est ignoré par git) :

```bash
cp .env.example .env
```

Puis renseigne ta clé API dans `.env` :

```env
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

> ⚠️ Ne commite jamais ce fichier. Il est déjà listé dans `.gitignore`.

### 3. Installer les dépendances Python

Il est recommandé d'utiliser un environnement virtuel :

```bash
cd backend
python -m venv .venv

# Activation sur Windows
.venv\Scripts\activate

# Activation sur macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

---

## Structure du projet

```
food-and-fit/
├── backend/
│   ├── recipe_generator.py     # Générateur de recette (appel API simple)
│   ├── recipe_chat.py          # Générateur avec contexte conversationnel
│   ├── requirements.txt        # Dépendances Python
│   └── ...                     # Modules à venir (MCP, agents, etc.)
├── frontend/                   # Next.js — disponible à partir de la Phase 5
├── .env                        # Variables d'environnement (non commité)
├── .env.example                # Template des variables d'environnement
├── .gitignore
└── README.md
```

---

## Lancer les scripts backend

Assure-toi d'être dans le dossier `backend/` avec l'environnement virtuel activé.

```bash
cd backend

# Générer une recette simple (appel API direct)
python recipe_generator.py

# Tester le contexte conversationnel multi-tours
python recipe_chat.py
```

---

## Fichier .env.example

Crée ce fichier à la racine pour faciliter l'onboarding sur un nouveau poste :

```env
# Clé API Anthropic — à obtenir sur https://console.anthropic.com
ANTHROPIC_API_KEY=

# (Phase 4) Intégration Strava
STRAVA_CLIENT_ID=
STRAVA_CLIENT_SECRET=
STRAVA_REFRESH_TOKEN=
```

---

## Dépendances Python (requirements.txt)

```
anthropic
python-dotenv
```

---

## Parcours de formation associé

Ce projet est développé en parallèle du parcours de formation **Anthropic Academy**. Chaque phase du projet correspond à un module du cursus officiel.

| Phase | Semaines | Cours Anthropic | Brique projet |
|-------|----------|-----------------|---------------|
| 1 | 1-2 | Building with the Claude API | Premier appel API, génération de recette |
| 2 | 3-4 | Prompting avancé + structured outputs | Plans nutrition et programmes sport en JSON |
| 3 | 5-6 | Introduction to Model Context Protocol | Serveur MCP "calendrier sportif" |
| 4 | 7-8 | MCP: Advanced Topics | Intégration Strava, liste de courses dynamique |
| 5 | 9-10 | Claude Code in Action | Scaffolding Next.js + API Python |
| 6 | 11-12 | Introduction to agent skills | Agents spécialisés nutrition / running / force |
| 7 | 13-14 | Intégration front Next.js + responsive | Interface complète, tableau de bord, objectifs |
| 8 | 15-16 | Consolidation, tests, déploiement | Food&Fit v1.0 déployé |

Formation disponible sur [anthropic.skilljar.com](https://anthropic.skilljar.com).

---

## Conventions de développement

- Les clés JSON retournées par Claude sont normalisées côté code (cf. `extract_json()` dans `recipe_chat.py`)
- Le `system prompt` de chaque module est centralisé dans une constante `SYSTEM_PROMPT` en haut de fichier
- `max_tokens` minimum recommandé : **2048** pour les réponses JSON structurées longues
- Toujours utiliser `python-dotenv` et `load_dotenv()` — jamais de clé API en dur dans le code

---

## Licence

Projet personnel à des fins d'apprentissage. Non destiné à un usage commercial.
