from datetime import date
import logik
import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026

# Quelle Seitenleiste https://docs.streamlit.io/develop/api-reference/layout/st.sidebar, abgerufen am 20.11.2026
# Quelle Rolle https://docs.streamlit.io/develop/tutorials/multipage/dynamic-navigation, abgerufen am 20.11.2026
# Quelle Textelemente wie Title und Header https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026

# Seitenleiste für die Rollenauswahl
st.sidebar.title("Rollenauswahl")
# Rolle
rolle = st.sidebar.radio("Wähle deine Rolle:", ["Fahrpersonal", "Urlaubsplanender"], key="rollen_auswahl")

# Datenbank initialisieren (neue Tabellen, neue Testdaten)
logik.datenbank_initialisieren()


if rolle == "Fahrpersonal":
    uebersicht = st.Page("pages/fahrpersonal_uebersicht.py", title="Übersicht")
    antrag1 = st.Page("pages/fahrpersonal_antrag1.py", title="Änderungsantrag1")
    antrag2 = st.Page("pages/fahrpersonal_antrag2.py", title="Änderungsantrag2")
    antrag3 = st.Page("pages/fahrpersonal_antrag3.py", title="Änderungsantrag3")
    pg = st.navigation([uebersicht, antrag1, antrag2, antrag3])
    pg.run()

elif rolle == "Urlaubsplanender":
    startseiteF = st.Page("pages/fahrpersonal_startseite.py", title="Startseite")
    antrag1 = st.Page("pages/fahrpersonal_antrag1.py", title="Änderungsantrag1")
    antrag2 = st.Page("pages/fahrpersonal_antrag2.py", title="Änderungsantrag2")
    antrag3 = st.Page("pages/fahrpersonal_antrag3.py", title="Änderungsantrag3")
    pg = st.navigation([startseiteF, antrag1, antrag2, antrag3])
    pg.run()



