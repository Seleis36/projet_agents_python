import streamlit as st
from dotenv import load_dotenv
import os
from agent import creer_agent

load_dotenv()

st.set_page_config(page_title="Agent LangChain", layout="wide")
st.title("Assistant Virtuel LangChain")

if "agent" not in st.session_state:
    with st.spinner("Initialisation de l'agent..."):
        st.session_state.agent = creer_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar pour les outils et réinitialisation
with st.sidebar:
    st.header("Outils disponibles")
    st.write([t.name for t in st.session_state.agent.tools])
    
    if st.button("Réinitialiser la conversation"):
        st.session_state.messages = []
        st.session_state.agent = creer_agent()
        st.success("Conversation réinitialisée.")
        st.rerun()

# Scénario de démo B2/C2
st.sidebar.markdown("---")
st.sidebar.subheader("Scénario de Démonstration (Mémoire)")
if st.sidebar.button("Lancer Scénario Démo"):
    questions_demo = [
        "Donne-moi les infos du client Sophie Bernard",
        "Quel produit lui recommandes-tu ?",
        "Calcule le prix TTC et dis-moi si elle peut se le permettre"
    ]
    for q in questions_demo:
        st.session_state.messages.append({"role": "user", "content": q})
        with st.chat_message("user"):
            st.markdown(q)
        with st.chat_message("assistant"):
            try:
                placeholder = st.empty()
                response = st.session_state.agent.invoke({"input": q})
                res_text = response.get('output', '')
                placeholder.markdown(res_text)
                st.session_state.messages.append({"role": "assistant", "content": res_text})
            except Exception as e:
                st.error(f"Erreur: {e}")

# Historique
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Champ de saisie
user_input = st.chat_input("Posez votre question...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
        
    with st.chat_message("assistant"):
        with st.spinner("Je réfléchis..."):
            try:
                response = st.session_state.agent.invoke({"input": user_input})
                res_text = response.get('output', '')
                st.markdown(res_text)
                st.session_state.messages.append({"role": "assistant", "content": res_text})
            except Exception as e:
                st.error(f"Erreur: {e}")

