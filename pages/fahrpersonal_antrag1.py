import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik

# Quelle Session State https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state, abgerufen am 20.11.2026
# Quelle Textelemente https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026
# Quelle text_input https://docs.streamlit.io/develop/api-reference/widgets/st.text_input, abgerufen am 21.11.2026
# Quelle radio https://docs.streamlit.io/develop/api-reference/widgets/st.radio, abgerufen am 21.11.2026
# Quelle pills (Ja/Nein) https://docs.streamlit.io/develop/api-reference/widgets/st.pills, abgerufen am 21.11.2026
# Quelle Layout in Spalten darstellen https://docs.streamlit.io/develop/api-reference/layout/st.columns, abgerufen am 21.11.2026
# Quelle Seiten wechseln https://docs.streamlit.io/develop/api-reference/navigation/st.switch_page, abgerufen am 20.11.2026


# Aufruf der aktuellen Sitzungsdaten, die in der 1. Seite des Änderungsantrages notwendig sind
###rolle = st.session_state["rollen_auswahl"] nicht mehr benötigt
mitarbeiterName = st.session_state["mitarbeiterName"]
mitarbeiterId = st.session_state["mitarbeiterId"]
print(f"ID {mitarbeiterId} und Mitarbeitername {mitarbeiterName}")

# Untertitel der 1. Seite des Änderungsantrages
st.subheader("Änderungsantrag")

# Autmatische Befüllung der Felder zur Person (Name, Dienstausweisnummer, Organisationseinheit)
name = st.text_input("Name:", value = mitarbeiterName, disabled = True)

danr = logik.lade_dienstausweisnummer(mitarbeiterId)
st.text_input("Dienstausweisnummer:", value = danr, disabled = True)

orgaEinheit = logik.lade_organisationseinheit(mitarbeiterId)
st.radio("Organisationseinheit:", options = orgaEinheit, disabled = True)


# Soziale Aspekte
st.write("**Sind soziale Aspekte zu berücksichtigen?**")

# Partner im Fahrdienst
optionsPartner = ["Ja", "Nein"]
partner = st.pills("Partner im Fahrdienst:", optionsPartner, selection_mode="single", key="optionPartner")
print(partner)

# Schulpflichtige Kinder
optionsSchulkinder = ["Ja", "Nein"]
schulkinder = st.pills("Schulpflichtige Kinder?", optionsSchulkinder, selection_mode="single", key="optionSchulkinder")
print(schulkinder)

# Kinder im Kindergarten
optionsKitakinder = ["Ja", "Nein"]
kitakinder = st.pills("Kindergartenkinder?", optionsKitakinder, selection_mode="single", key="optionKitakinder")
print(kitakinder)

# Weitere soziale Aspekte
weiteres = st.text_input("Weitere Angaben:")

# Buttons mittels Spalten nebeneinander darstellen 
# Button "Abbrechen" wechselt zurück zur Übersicht
# Button "Weiter" wechselt zur 2. Seite des Änderungsantrages
spalte1, spalte2 = st.columns(2)

with spalte1:
    if st.button("Abbrechen"):
        st.switch_page("pages/fahrpersonal_uebersicht.py")

with spalte2:
    if st.button("Weiter"):
        st.switch_page("pages/fahrpersonal_antrag2.py")