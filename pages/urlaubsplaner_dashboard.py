import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik

# Quelle Metric https://docs.streamlit.io/develop/api-reference/data/st.metric, abgerufen am 22.11.2026

rolle = st.session_state["rollen_auswahl"]

st.title("Urlaubsplanung 2027")

a, b, c = st.columns(3)
d, e, f = st.columns(3)

# Auswahl Betriebshof / Organisationseinheit
betriebshof = st.selectbox("Betriebshof", ["Lichtenberg", "Marzahn", "Weissensee", "Adlershof"], disabled=False, key="betriebshof")

anzahlMitarbeitende = logik.lade_AnzahlMitarbeitendeProHof(betriebshof)

a.metric("Betriebshof", "30°F", "-9°F", border=True)
b.metric("Quotengruppe", "4 mph", "2 mph", border=True)
c.metric("Anzahl Fahrpersonale", anzahlMitarbeitende, border=True)

d.metric("Zeitraum", "77%", "5%", border=True)
e.metric("Monat", "30.34 inHg", "-2 inHg", border=True)
f.metric("Tage über Quote", "30.34 inHg", "-2 inHg", border=True)


if st.button("Änderungswünsche bearbeiten"):
        st.switch_page("pages/urlaubsplaner_details.py")