import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik
from datetime import date

# Quelle Session State https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state, abgerufen am 20.11.2026
# Quelle Textelemente https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026
# Quelle For-Schleife https://www.python-lernen.de/for-schleife.htm, abgerufen am 21.11.2026
# Quelle Layout in Spalten darstellen https://docs.streamlit.io/develop/api-reference/layout/st.columns, abgerufen am 21.11.2026
# Quelle Seiten wechseln https://docs.streamlit.io/develop/api-reference/navigation/st.switch_page, abgerufen am 20.11.2026

###rolle = st.session_state["rollen_auswahl"] nicht mehr benötigt

# Aufruf der aktuellen Sitzungsdaten, die in der 3. Seite des Änderungsantrages notwendig sind
mitarbeiterId = st.session_state["mitarbeiterId"]
auswahlUrlaubsteil = st.session_state["auswahlUrlaubsteil"]
# Zeitraum 1 aus Session
zrVon1 = st.session_state["zeitraumVon1"]
zrBis1 = st.session_state["zeitraumBis1"]
prio1 = st.session_state["prio1"]
print(zrVon1)
# Zeitraum 2 aus Session
zrVon2 = st.session_state["zeitraumVon2"]
zrBis2 = st.session_state["zeitraumBis2"]
prio2 = st.session_state["prio2"]
# Zeitraum 3 aus Session
zrVon3 = st.session_state["zeitraumVon3"]
zrBis3 = st.session_state["zeitraumBis3"]
prio3 = st.session_state["prio3"]

# Untertitel der 3. Seite des Änderungsantrages
st.subheader("Änderungsantrag")

# Text Geändertet Urlaub
st.write("**Geänderter Urlaub**")

# Ausgabe aller gewählten Urlaubsteile mittels For-Schleife
for zeile in auswahlUrlaubsteil:
    st.write(zeile)

# Text Gewünschter Urlaub
st.write("**Gewünschter Urlaub**")
# Ausgabe der Zeiträume 1-3
st.text(f"Zeitraum 1 \n{zrVon1} bis {zrBis1} mit Prio {prio1}")
st.text(f"Zeitraum 2 \n{zrVon2} bis {zrBis2} mit Prio {prio2}")
st.text(f"Zeitraum 3 \n{zrVon3} bis {zrBis3} mit Prio {prio3}")

# Text Hinweis
st.write("**Hinweis**")

# Prüfung der drei Zeiträume nach Konflikten
konflikte1 = logik.pruefe_konflikte(zrVon1, zrBis1, mitarbeiterId)
konflikte2 = logik.pruefe_konflikte(zrVon2, zrBis2, mitarbeiterId)
konflikte3 = logik.pruefe_konflikte(zrVon3, zrBis3, mitarbeiterId)

# Wenn der 1. Zeitraum Konflikte aufweist, dann soll dies mittels Mitteilung hervorgehoben werden
# Auch sollen die Konflikttage, die Begründung und zwei Alternativvorschläge durch Ollama ausgegeben werden
if konflikte1: 
    st.error("Konflikt in Zeitraum 1")
    #for konflikt in konflikte1:
    #    st.error(konflikt['kalendertag'])

    # KI-Antwort
    kiAntwort = logik.generiere_alternativeVorschlaege(zrVon1, zrBis1, konflikte1, mitarbeiterId)
    # Ausgabe im JSON-Format
    st.write(kiAntwort)

    # Einzelne Ausgabe der Begründung und Listensicht für Konflikttage und Alternativvorschläge
    st.write("**Begründung**")
    st.write(kiAntwort.begruendung)

    st.write("**Konflikttage**")
    for konfliktTage in kiAntwort.konflikte:
        st.write(konfliktTage)

    st.write("**KI-Vorschläge**")
    for vorschlag in kiAntwort.alternativvorschlaege:
        st.write(f"{vorschlag.von} bis {vorschlag.bis}")
else: 
    st.success("Es bestehen keine Konflikte im Zeitraum 1")

if konflikte2: 
    st.error("Konflikt in Zeitraum 2")
    #for konflikt in konflikte2:
    #    st.error(konflikt['kalendertag'])

    # KI-Antwort
    kiAntwort = logik.generiere_alternativeVorschlaege(zrVon2, zrBis2, konflikte2, mitarbeiterId)
    # Ausgabe im JSON-Format
    st.write(kiAntwort)
  
    # Einzelne Ausgabe der Begründung und Listensicht für Konflikttage und Alternativvorschläge
    st.write("**Begründung**")
    st.write(kiAntwort.begruendung)
  
    st.write("**Konflikttage**")
    for konfliktTage in kiAntwort.konflikte:
        st.write(konfliktTage)
  
    st.write("**KI Vorschläge**")
    for vorschlag in kiAntwort.alternativvorschlaege:
        st.write(f"{vorschlag.von} bis {vorschlag.bis}")  
else: 
    st.success("Es bestehen keine Konflikte im Zeitraum 2")

if konflikte3: 
    st.error("Konflikt in Zeitraum 3")
    #for konflikt in konflikte3:
    #    st.error(konflikt['kalendertag'])

    # KI-Antwort
    kiAntwort = logik.generiere_alternativeVorschlaege(zrVon3, zrBis3, konflikte3, mitarbeiterId)
    # Ausgabe im JSON-Format
    st.write(kiAntwort)
    
    # Einzelne Ausgabe der Begründung und Listensicht für Konflikttage und Alternativvorschläge
    st.write("**Begründung**")
    st.write(kiAntwort.begruendung)
    
    st.write("**Konflikttage**")
    for konfliktTage in kiAntwort.konflikte:
        st.write(konfliktTage)
    
    st.write("**KI Vorschläge**")
    for vorschlag in kiAntwort.alternativvorschlaege:
        st.write(f"{vorschlag.von} bis {vorschlag.bis}")
else: 
    st.success("Es bestehen keine Konflikte im Zeitraum 3")




# Buttons mittels Spalten nebeneinander darstellen 
# Button "Abbrechen" wechselt zurück zur Übersicht
# Button "Eigenen Zeitraum senden" wechselt zurück zur Übersicht und speichert die eingetragenen Antragsdaten
# Button "Vorschlag KI senden" wechselt zurück zur Übersicht und speichert die vorgeschlagenen Antragsdaten
spalte1, spalte2, spalte3 = st.columns(3)

with spalte1:
    if st.button("Abbrechen"):
        st.switch_page("pages/fahrpersonal_uebersicht.py")

with spalte2:
    if st.button("Eigenen Zeitraum senden"):
        st.switch_page("pages/fahrpersonal_uebersicht.py")

with spalte3:
    if st.button("Vorschlag KI senden"):
        st.switch_page("pages/fahrpersonal_uebersicht.py")



