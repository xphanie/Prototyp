import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik # Aufruf der Funktionen innerhalb der Backend-Datei logik.py

# Quelle Textelemente https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026
# Quelle Write für kursiv und fett https://docs.streamlit.io/develop/api-reference/write-magic/st.write, abgerufen am 20.11.2026
# Quelle Session_State https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state, abgeurfen am 20.11.2026
# Quelle Status-Elemente https://docs.streamlit.io/develop/api-reference/status, abgerufen am 21.11.2026
# Quelle For-Schleife https://www.python-lernen.de/for-schleife.htm, abgerufen am 21.11.2026
# Quelle Index zur Ermittlung eines bestimmten Wertes https://studyflix.de/informatik/python-liste-3165, abgerufen am 21.11.2026
# Quelle Seiten wechseln https://docs.streamlit.io/develop/api-reference/navigation/st.switch_page, abgerufen am 20.11.2026

###rolle = st.session_state["rollen_auswahl"] nicht mehr benötigt

# Titel der Ansicht
st.title("Mein Urlaub 2027")

# Miterarbeiternamen für Beispiel auswählen (würde sich im Betrieb anhand der Kennung automatisch auswählen)
# Session_state sorgt dafür, dass die Daten in der aktuellen Sitzung und somit beim Wechseln der Ansichten bestehen bleiben
name = st.selectbox("Name:", logik.lade_mitarbeiternamen())
st.session_state["mitarbeiterName"] = name

# MitarbeiterId laden, um Tabellen zu verknüpfen
mitarbeiterId = logik.lade_mitarbeiterId(name)
st.session_state["mitarbeiterId"] = mitarbeiterId

# Urlaubsanprüche (Grundurlaub, Formelurlaub, Schwerbehindertenurlaub, )
grundurlaub = logik.lade_grundurlaub(mitarbeiterId)
formelurlaub = logik.lade_formelurlaub(mitarbeiterId)
nachtzusatzurlaub = logik.lade_nachtzusatzurlaub(mitarbeiterId)
schwerbehindertenzusatzurlaub = logik.lade_schwerbehindertenzusatzurlaub(mitarbeiterId)
gesamtanspruch = (grundurlaub + formelurlaub + nachtzusatzurlaub + schwerbehindertenzusatzurlaub)

# Urlaubsschlüssel
urlaubsschluesselnr = logik.lade_urlaubsschluesselnr(mitarbeiterId)
sommerzeitraum = logik.lade_sommerzeitraum(mitarbeiterId, 2027, "sommer")
winterzeitraum = logik.lade_winterzeitraum(mitarbeiterId, 2027, "winter")
st.session_state["sommerZr"] = sommerzeitraum
st.session_state["winterZr"] = winterzeitraum

# Information, dass Vorplanung erfolgt ist und Änderungswünsche angemeldet werden können
st.write("*Dein Jahresurlaub für 2027 ist vorgeplant.*")
st.info("Änderungswünsche können im Zeitraum vom 15.07. - 15.08.2026 angemeldet werden")

# Mein Urlaubsanspruch
st.subheader("Mein Urlaubsanspruch:")
st.text(f"Grundurlaub: {grundurlaub} \nFormelurlaub: {formelurlaub} \nNachtzusatzurlaub: {nachtzusatzurlaub} \nSchwerbehindertenzusatzurlaub: {schwerbehindertenzusatzurlaub}")
st.write(f"**Zu verplanender Anspruch: {gesamtanspruch}**")

# Mein Urlaubsschlüssel
st.subheader("Mein Urlaubsschlüssel:")
st.write(f"**Urlaubsschlüssel: {urlaubsschluesselnr}**")

# Sommerzeitraum Urlaubsschlüssel
# For-Schleife zur Ermittlung der zugehörigen Sommerzeiträume, falls mehrere bestehen
# Der Index für zeile[0] gibt das Startdatum und zeile[1] das Enddatum des jeweiligen Zeitraumes an
st.write("*Sommerzeitraum:*")
for zeile in sommerzeitraum:
    st.write(f"{zeile[0]} bis {zeile[1]}")

# Winterzeitraum Urlaubsschlüssel
# For-Schleife zur Ermittlung der zugehörigen Winterzeiträume, falls mehrere bestehen
# Der Index für zeile[0] gibt das Startdatum und zeile[1] das Enddatum des jeweiligen Zeitraumes an
st.write("*Winterzeitraum:*")
for zeile in winterzeitraum:
    st.write(f"{zeile[0]} bis {zeile[1]}")

# Seite 1 des Änderungsantrages aufrufen
if st.button("Änderungsantrag stellen"):
        st.switch_page("pages/fahrpersonal_antrag1.py")