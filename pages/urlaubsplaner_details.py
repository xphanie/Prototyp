import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik

# Quelle Metric https://docs.streamlit.io/develop/api-reference/data/st.metric, abgerufen am 22.11.2026

rolle = st.session_state["rollen_auswahl"]

st.title("Urlaubswunsch bearbeiten")