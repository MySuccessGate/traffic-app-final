# Copyright (c) 2026 Ibrahim OLAOYE. Tous droits réservés.
import streamlit as st
from traductions import TEXTES

st.set_page_config(page_title="Traffic Intelligence System", page_icon="🚦", layout="wide")

if 'langue' not in st.session_state:
    st.session_state.langue = "Français"

langue_choisie = st.sidebar.selectbox(
    "🌐 Langue / Language", 
    list(TEXTES.keys()),
    index=list(TEXTES.keys()).index(st.session_state.langue)
)

if langue_choisie != st.session_state.langue:
    st.session_state.langue = langue_choisie
    st.rerun()

t = TEXTES[st.session_state.langue]

if st.session_state.langue == "العربية":
    st.markdown("""
    <style>
    .stApp { direction: rtl; text-align: right; }
    </style>
    """, unsafe_allow_html=True)

if "page" not in st.query_params:
    st.query_params["page"] = "v1"

page_v1 = st.Page("app_v1_ancien.py", title="Ancien Modèle (V1)", icon="🔢")
page_transition = st.Page("page_transition.py", title="Mise à jour (V2.0)", icon="🔄")
page_v2 = st.Page("app_v2.py", title="Intelligence Décisionnelle (V2.0)", icon="🧠")

pg = st.navigation([page_v1, page_transition, page_v2])
pg.run()