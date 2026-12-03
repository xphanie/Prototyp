import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik
from datetime import timedelta, date

# Quelle Session State https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state, abgerufen am 20.11.2026
# Quelle Textelemente https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026
# Quelle Seiten wechseln https://docs.streamlit.io/develop/api-reference/navigation/st.switch_page, abgerufen am 20.11.2026
# Quelle Layout in Spalten darstellen https://docs.streamlit.io/develop/api-reference/layout/st.columns, abgerufen am 21.11.2026



rolle = st.session_state["rollen_auswahl"]

mitarbeiterId = st.session_state["mitarbeiterId"]

st.subheader("Änderungsantrag")

st.write("**Geänderter Urlaub**")

auswahlUrlaubsteil = st.session_state["auswahlUrlaubsteil"]

for zeile in auswahlUrlaubsteil:
    st.write(zeile)

st.write("**Gewünschter Urlaub**")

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

st.text(f"Zeitraum 1 \n{zrVon1} bis {zrBis1} mit Prio {prio1}")
st.text(f"Zeitraum 2 \n{zrVon2} bis {zrBis2} mit Prio {prio2}")
st.text(f"Zeitraum 3 \n{zrVon3} bis {zrBis3} mit Prio {prio3}")


st.write("**Hinweis**")

mitarbeiterId = st.session_state["mitarbeiterId"]

kalendertag = date.fromisoformat("2027-05-15")
print(f"Wochentag: {logik.ermittlung_wochentag_feiertag(kalendertag)}")
# Quote mit Anzahl Mitarbeitende und Prozent
print(f"QuotenId, Quotenname, Anzahl Mitarbeitende, Prozent: {logik.ermittlung_quote_mitarbeiteranzahl_prozent(kalendertag, mitarbeiterId)}")


# Prüfung der drei Zeiträume
konflikte1 = logik.pruefe_konflikte(zrVon1, zrBis1, mitarbeiterId)
konflikte2 = logik.pruefe_konflikte(zrVon2, zrBis2, mitarbeiterId)
konflikte3 = logik.pruefe_konflikte(zrVon3, zrBis3, mitarbeiterId)

if konflikte1: 
    st.error("Konflikt in Zeitraum 1")
    for konflikt in konflikte1:
        st.error(konflikt['kalendertag'])

    vorschlaege = logik.generiere_alternativeVorschlaege(zrVon1, zrBis1, konflikte1, mitarbeiterId)
    st.write(vorschlaege)

    for vorschlag in vorschlaege.alternativvorschlaege:
        st.write(f"Alternativvorschlag: {vorschlag.von} bis {vorschlag.bis}")
        #st.write(f"Begründung: {vorschlag.begruendung}")
else: 
    st.success("Es bestehen keine Konflikte im Zeitraum 1")

if konflikte2: 
    st.error("Konflikt in Zeitraum 2")
    for konflikt in konflikte2:
        st.error(konflikt['kalendertag'])
else: 
    st.success("Es bestehen keine Konflikte im Zeitraum 2")

if konflikte3: 
    st.error("Konflikt in Zeitraum 3")
    for konflikt in konflikte3:
        st.error(konflikt['kalendertag'])
else: 
    st.success("Es bestehen keine Konflikte im Zeitraum 3")




# Vorschlag Alternativzeiträume durch KI
st.write("**Vorschlag KI**")




# Mehrere Spalten
spalte1, spalte2, spalte3 = st.columns(3)

# Zur Startseite zurück wechseln
with spalte1:
    if st.button("Abbrechen"):
        st.switch_page("pages/fahrpersonal_uebersicht.py")

# Aktion auslösen
with spalte2:
    if st.button("Eigenen Zeitraum senden"):
        st.switch_page("pages/fahrpersonal_startseite.py")

with spalte3:
    if st.button("Vorschlag KI senden"):
        st.switch_page("pages/fahrpersonal_startseite.py")


