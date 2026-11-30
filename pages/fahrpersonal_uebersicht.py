import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik

# Quelle Textelemente https://docs.streamlit.io/develop/api-reference/text, abgerufen am 20.11.2026
# Quelle Write für kursiv und fett https://docs.streamlit.io/develop/api-reference/write-magic/st.write, abgerufen am 20.11.2026
# Quelle Seiten wechseln https://docs.streamlit.io/develop/api-reference/navigation/st.switch_page, abgerufen am 20.11.2026
# Quelle Status-Elemente https://docs.streamlit.io/develop/api-reference/status, abgerufen am 21.11.2026
# Quelle Mehrfachzuweisung https://mariuzka.github.io/amp_page/06/amp06a_03_exkurs_mehrfachzuweisung.html, abgerufen am 23.11.2026

rolle = st.session_state["rollen_auswahl"]

st.title("Mein Urlaub 2027")

# Miterarbeiternamen für Beispiel auswählen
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
st.write("*Sommerzeitraum:*")
for zeile in sommerzeitraum:
    st.write(f"{zeile[0]} bis {zeile[1]}")

# Winterzeitraum Urlaubsschlüssel
st.write("*Winterzeitraum:*")
for zeile in winterzeitraum:
    st.write(f"{zeile[0]} bis {zeile[1]}")

# Seite 1 des Änderungsantrages aufrufen
if st.button("Änderungsantrag stellen"):
        st.switch_page("pages/fahrpersonal_antrag1.py")