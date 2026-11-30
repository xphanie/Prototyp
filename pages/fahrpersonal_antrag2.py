import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
from datetime import date
import logik

# Quelle Session State https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state, abgerufen am 20.11.2026
# Quelle Textelemente https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026
# Quelle Seiten wechseln https://docs.streamlit.io/develop/api-reference/navigation/st.switch_page, abgerufen am 20.11.2026
# Quelle Auswahlbox, Mehrfachauswahl https://docs.streamlit.io/develop/api-reference/widgets, abgerufen am 21.11.2026
# Quelle Status-Elemente https://docs.streamlit.io/develop/api-reference/status, abgerufen am 21.11.2026

rolle = st.session_state["rollen_auswahl"]

st.subheader("Änderungsantrag")

# Angabe welcher Urlaubsteil geändert werden soll
st.write("**Welcher Urlaub soll geändert werden?**")

sommerzeitraum = st.session_state["sommerZr"]
winterzeitraum = st.session_state["winterZr"]


# Quelle append (Eintrag am Ende einer Liste anhängen) https://www.python-lernen.de/listen-methoden.htm?q=append, abgerufen am 24.11.2026
# Quelle for-Schleife https://www.python-lernen.de/hangman-python-programmieren.htm?q=for+zeile, abgerufen am 24.11.2026
zeitraeume = []
for zeile in sommerzeitraum:
    zeitraeume.append(f"Sommer: {zeile[0]} – {zeile[1]}")
for zeile in winterzeitraum:
    zeitraeume.append(f"Winter: {zeile[0]} – {zeile[1]}")
auswahlUrlaubsteil = st.multiselect("Sommerzeitraum bzw. Winterzeitraum:", zeitraeume)
st.session_state["auswahlUrlaubsteil"] = auswahlUrlaubsteil


# Angabe welcher Zeitraum gewünscht wird
st.write("**Welcher Zeitraum wünschst du dir?**")

# Zeitraum 1
st.text("Zeitraum 1")

# Eingabe Datumsbereich 
# Quelle Datumseingabe https://docs.streamlit.io/develop/api-reference/widgets/st.date_input, abgerufen am 21.11.2026
zrVon1 = st.date_input("von:", value=date.today(), key="zrVon1")
zrBis1 = st.date_input("bis:", value=date.today(), key="zrBis1")

if zrVon1 is not None and zrBis1 is not None: 
    if zrVon1 > zrBis1:
        st.error("Das Startdatum darf nicht nach dem Enddatum liegen.")
else: st.error("Die Zeiträume müssen noch ausgewählt werden.")

# Auswahl der Priorität
# Quelle Pills https://docs.streamlit.io/develop/api-reference/widgets/st.pills, abgerufen am 21.11.2026
selectionPrio1 = st.pills("Priorität", ["1", "2", "3"], selection_mode="single", key="optionPrio1")

# Speicherung der Daten für die Session
st.session_state["zeitraumVon1"] = zrVon1
st.session_state["zeitraumBis1"] = zrBis1
st.session_state["prio1"] = selectionPrio1


# Zeitraum 2
st.text("Zeitraum 2")

# Eingabe Datumsbereich für Zeitraum 2
zrVon2 = st.date_input("von:", value=None, key="zrVon2")
zrBis2 = st.date_input("bis:", value=None, key="zrBis2")

if (zrVon2 is not None and zrBis2 is None) or (zrVon2 is None and zrBis2 is not None):
       st.error("Der Zeitraum ist unvollständig")
if (zrVon2 is not None and zrBis2 is not None) and zrVon2 > zrBis2:
        st.error("Das Startdatum darf nicht nach dem Enddatum liegen.")

# Auswahl der Priorität Zeitraum 2
selectionPrio2 = st.pills("Priorität", ["1", "2", "3"], selection_mode="single", key="optionPrio2")

# Speicherung der Daten für die Session
st.session_state["zeitraumVon2"] = zrVon2
st.session_state["zeitraumBis2"] = zrBis2
st.session_state["prio2"] = selectionPrio2


# Zeitraum 3
st.text("Zeitraum 3")

# Eingabe Datumsbereich für Zeitraum 3
zrVon3 = st.date_input("von:", value=None, key="zrVon3")
zrBis3 = st.date_input("bis:", value=None, key="zrBis3")

if (zrVon3 is not None and zrBis3 is None) or (zrVon3 is None and zrBis3 is not None):
       st.error("Der Zeitraum ist unvollständig")
if (zrVon3 is not None and zrBis3 is not None) and zrVon3 > zrBis3:
        st.error("Das Startdatum darf nicht nach dem Enddatum liegen.")

# Auswahl der Priorität Zeitraum 3
selectionPrio3 = st.pills("Priorität", ["1", "2", "3"], selection_mode="single", key="optionPrio3")

# Speicherung der Daten für die Session
st.session_state["zeitraumVon3"] = zrVon3
st.session_state["zeitraumBis3"] = zrBis3
st.session_state["prio3"] = selectionPrio3


# Seiten wechseln
if st.button("Abbrechen"):
        st.switch_page("pages/fahrpersonal_uebersicht.py")

if st.button("Zeitraum prüfen"):
        st.switch_page("pages/fahrpersonal_antrag3.py")