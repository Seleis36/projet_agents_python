# TP Agent LangChain - Améliorations

Ce projet contient l'ensemble des parties demandées dans le TP de fin de session pour l'Agent LangChain.

## Notes d'implémentation / Écarts avec le sujet

- **Base de données (Parties A1 et D1)** : Le titre de la partie A1 mentionnait l'utilisation de MySql/Postgres, mais le détail des consignes demandait spécifiquement la création d'une base de données locale avec le module `sqlite3` (`database.db` et le script `init_db.py`). Le choix a donc été fait de suivre strictement cette instruction détaillée avec SQLite. Par conséquent, la base de données PostgreSQL demandée dans la partie D1 n'a pas été implémentée ; l'agent s'appuie sur la base SQLite existante et sur l'API `yfinance` pour ses réponses.
- **Modèle IA (Partie D1)** : Le sujet mentionnait l'intégration d'un "agent Claude". Cependant, puisque les clés d'API fournies étaient des clés OpenAI et non des clés Anthropic, c'est un modèle OpenAI (`ChatOpenAI`) qui a été utilisé à la place.

## Installation et Lancement

### 1. Installation des dépendances

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configuration

Créer un fichier `.env` à la racine à l'aide de `.env.example` et y insérer vos clés APIs.

```bash
cp .env.example .env
```

### 3. Initialisation de la base SQLite

```bash
python init_db.py
```

### 4. Lancer l'interface Streamlit (UI)

```bash
streamlit run app.py
```

### 5. Lancer l'API FastAPI REST

```bash
uvicorn api:app --reload
```

L'API sera disponible sur `http://localhost:8000` et la documentation sur `http://localhost:8000/docs`. Vous pouvez envoyer une requête `.post("/api/agent/query", json={"query": "Ton texte"})`.
