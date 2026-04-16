import os
from langchain_classic.tools import Tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_experimental.tools import PythonREPLTool

from tools.database import rechercher_client, rechercher_produit
from tools.finance import obtenir_cours_action, obtenir_cours_crypto
from tools.calculs import calculer_interets_composes, calculer_marge, calculer_mensualite_pret, calculer_tva
from tools.api_publique import convertir_devise
from tools.texte import extraire_mots_cles, formater_rapport, resumer_texte
from tools.recommandation import recommander_produits
from tools.portefeuille import evaluer_portefeuille

# A3 - Recherche Web avec TavilySearch
# On fournit ici une clé par défaut pour éviter un crash silencieux lié à Pydantic au moment de l'import
outil_recherche = TavilySearchResults(max_results=3, tavily_api_key=os.environ.get('TAVILY_API_KEY') or 'tvly-dummydummydummydummydummydumm')

# B2 - PythonREPLTool
python_repl = PythonREPLTool()
python_repl.description = (
    'Exécute du code Python pour des calculs complexes ou traitements '
    'de données non couverts par les autres outils. '
    'Entrée : code Python valide sous forme de chaîne.'
)
# ATTENTION SECURITE : cet outil exécute du code arbitraire.
# Ne jamais utiliser en production sans sandbox.

tools = [
    # ── Outil 1 : Base de données ─────────────────────────────────────
    Tool(name='rechercher_client', func=rechercher_client,
         description='Recherche un client par nom ou ID (ex: C001). Retourne solde, type de compte.'),
    Tool(name='rechercher_produit', func=rechercher_produit,
         description='Recherche un produit par nom ou ID. Retourne prix HT, TVA, prix TTC, stock.'),
    # ── Outil 2 : Données financières ─────────────────────────────────
    Tool(name='cours_action', func=obtenir_cours_action,
         description='Cours boursier d\'une action. Entrée : symbole majuscule ex AAPL, MSFT, TSLA, LVMH, AIR.'),
    Tool(name='cours_crypto', func=obtenir_cours_crypto,
         description='Cours d\'une crypto. Entrée : symbole ex BTC, ETH, SOL.'),
    Tool(name='evaluer_portefeuille', func=evaluer_portefeuille,
         description='Calcule la valeur totale d\'un portefeuille. '
                     'Entrée : liste d\'actions au format SYMBOLE:QUANTITE séparés par | (ex: AAPL:10|MSFT:5).'),
    # ── Outil 3 : Calculs financiers ──────────────────────────────────
    Tool(name='calculer_tva', func=calculer_tva,
         description='Calcule TVA et prix TTC.\nATTENTION: Vous devez passer une UNIQUE chaîne de caractères EXACTEMENT de ce format: "prix_ht,taux"\nExemple exact: "100,20"'),
    Tool(name='calculer_interets', func=calculer_interets_composes,
         description='Intérêts composés.\nATTENTION: Vous devez passer une UNIQUE chaîne de caractères EXACTEMENT de ce format: "capital,taux_annuel,années"\nExemple: "10000,5,3"'),
    Tool(name='calculer_marge', func=calculer_marge,
         description='Marge commerciale.\nATTENTION: Vous devez passer une UNIQUE chaîne de caractères EXACTEMENT de ce format: "prix_vente,cout_achat"\nExemple: "150,80"'),
    Tool(name='calculer_mensualite', func=calculer_mensualite_pret,
         description='Mensualité prêt.\nATTENTION: Vous devez passer une UNIQUE chaîne de caractères EXACTEMENT de ce format: "capital,taux_annuel,mois"\nExemple: "200000,3.5,240"'),
    # ── Outil 4 : API publique ────────────────────────────────────────
    Tool(name='convertir_devise', func=convertir_devise,
         description='Conversion devises.\nATTENTION: Vous devez passer une UNIQUE chaîne de caractères EXACTEMENT de ce format: "montant,DEV_SOURCE,DEV_CIBLE"\nExemple: "100,USD,EUR"'),
    # ── Outil 5 : Transformation de texte ────────────────────────────
    Tool(name='resumer_texte', func=resumer_texte,
         description='Résume un texte et donne des statistiques. Entrée : texte complet.'),
    Tool(name='formater_rapport', func=formater_rapport,
         description='Formate en rapport. Entrée : Cle1:Val1|Cle2:Val2.'),
    Tool(name='extraire_mots_cles', func=extraire_mots_cles,
         description='Extrait les mots-clés d\'un texte. Entrée : texte complet.'),
    # ── Outil 6 : Recommandation ─────────────────────────────────────
    Tool(name='recommander_produits', func=recommander_produits,
         description='Recommandations produits.\nATTENTION: Vous devez passer une UNIQUE chaîne de caractères EXACTEMENT de ce format: "budget,categorie,type_compte"\nExemple exact: "300,Informatique,Premium"'),
    outil_recherche,
    python_repl
]

def creer_agent():
    """Crée et retourne un agent LangChain configuré avec mémoire."""
    from langchain_openai import ChatOpenAI
    from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
    from langchain_classic import hub
    from langchain_classic.memory import ConversationBufferMemory

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv('OPENAI_API_KEY')
    )
    
    # Prompt adapté (nécessite ChatPromptTemplate pour create_openai_tools_agent)
    prompt = hub.pull("hwchase17/openai-tools-agent")

    agent = create_openai_tools_agent(llm, tools, prompt)
    
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=memory,
        verbose=True,
        max_iterations=10,
        handle_parsing_errors=True
    )
    return agent_executor

def interroger_agent(agent, question: str):
    """Envoie une question à l'agent et retourne la réponse finale."""
    print(f"\n{'='*60}")
    print(f"Question : {question}")
    print('='*60)
    try:
        result = agent.invoke({"input": question})
        reponse = result.get('output', 'Pas de réponse')
        print(f"\nRéponse finale : {reponse}")
        return result
    except Exception as e:
        print(f"Erreur : {e}")
        return {"output": f"Erreur : {e}"}
