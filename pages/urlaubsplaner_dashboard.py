import streamlit as st # Quelle https://streamlit.io, abgerufen am 20.11.2026
import logik
import pandas as pd # Quelle https://docs.streamlit.io/develop/api-reference/data/st.table, abgerufen am 11.12.2026
from datetime import date, datetime, timedelta # Quelle https://docs.streamlit.io/develop/api-reference/widgets/st.date_input, abgerufen am 12.12.2ß26

rolle = st.session_state["rollen_auswahl"]

st.title("Urlaubsplanung 2027")

col1, col2, col3, col4, col5, col6 = st.columns(6)
col7, col8 = st.columns(2)

# Volle Bildschirmbreite nutzen
st.set_page_config(layout="wide")


# Auswahl Betriebshof / Organisationseinheit
betriebshof = col1.selectbox("Betriebshof", logik.lade_Hoefe(), disabled=False, key="betriebshof")

# Auswahl Quotengruppe
quotengruppe =col2.selectbox("Quotengruppe", logik.lade_Quotengruppen(betriebshof), disabled=False, key="quotengruppe")
quotengruppenId = logik.lade_QuotenId(quotengruppe)

print(f"Auswahl Betriebshof: {betriebshof}, Auswahl Quotengruppe: {quotengruppe}")

# Anzahl Fahrpersonale nach Auswahl Betriebshof und Quotengruppe
# Quelle https://docs.streamlit.io/develop/api-reference/data/st.metric, abgerufen am 12.12.2026
anzahlMitarbeitende = logik.lade_AnzahlMitarbeitendeProQuote(betriebshof, quotengruppe)
col3.metric("Anzahl Fahrpersonale", anzahlMitarbeitende)


# Auswahl Zeitraum
nachstesJahr = datetime.now().year + 1
beginn = date(nachstesJahr, 1, 1)
ende = date(nachstesJahr, 12, 31)
auswahlZeitraum = col7.date_input("Zeitraum", (beginn, beginn + timedelta(days=7)), beginn, ende, format="DD.MM.YYYY", key="zeitraum")

# Datumsbereich für die Tabelle erstellen ChatGPT
zeitraum = pd.date_range(start=auswahlZeitraum[0], end=auswahlZeitraum[1], freq="D")

# Backend ermittle_Urlaubsplanung aufrufen, um die Daten für die Tabelle zu erhalten
tabellenDaten = logik.ermittle_urlaubsplanung(zeitraum, quotengruppe, quotengruppenId, anzahlMitarbeitende)

# Tabelle - Daten hinzufügen und Spaltennamen definieren, Daten in DataFrame umwandeln
# Quelle https://docs.streamlit.io/develop/api-reference/data/st.table, abgerufen am 12.12.2026
tabelleQuote = pd.DataFrame(tabellenDaten, columns=["Datum", "Geplant/Quote", "Reserve", "Status"])

# Tabelle anzeigen
col7.subheader("Urlaubsplanung - Quotenübersicht")
col7.table(tabelleQuote)

anzahlOffeneAenderungswuensche = logik.ermittle_AnzahlOffeneAenderungswünsche(quotengruppenId)
col4.metric("Offene Änderungswünsche", anzahlOffeneAenderungswuensche)

anzahlGenehmigteAenderungswuensche = logik.ermittle_AnzahlGenehmigteAenderungswünsche(quotengruppenId)
col5.metric("Genehmigte Änderungswünsche", anzahlGenehmigteAenderungswuensche)


# Tabelle für offene Änderungswünsche und Prioritäten
offene_aenderungswuensche = logik.ermittle_offeneAenderungswuensche(quotengruppenId)
tabelleAenderungswuensche = pd.DataFrame(offene_aenderungswuensche, columns=[
        "Danr", "Name", "Betriebshof", "WunschID", "Antragsnr", "Partner", "SchulpflichtigeKinder", "Kindergartenkinder", "WeitereAngaben",
          "Geänderter Urlaubsteil", "WunschVon", "WunschBis", "Priorität", "MitarbeiterId", "Prüfung"
])

col8.subheader("Offene Änderungswünsche")

auswahl = col8.dataframe(tabelleAenderungswuensche[["Danr", "WunschVon", "WunschBis", "Priorität", "Prüfung"]], on_select="rerun", selection_mode="single-row")


# Detailansicht nach Auswahl eines offenen Änderungswunsches
if auswahl.selection.rows:
        index = auswahl.selection.rows[0]
        antrag = tabelleAenderungswuensche.iloc[index]

        col8.subheader("Details")

        col8.write(f"**Antragsnummer:** {antrag['Antragsnr']}")
        col8.write(f"**{antrag['Name']}** ({antrag['Danr']})")
        col8.write(f"**Betriebshof:** {antrag['Betriebshof']}")
        col8.write(f"Wunschzeitraum von {antrag['WunschVon']} bis {antrag['WunschBis']} ")
        col8.write(f"**Priorität** {antrag['Priorität']}")
        col8.write(f"**Partner:** {antrag['Partner']}")
        col8.write(f"**Schulpflichtige Kinder:** {antrag['SchulpflichtigeKinder']}")
        col8.write(f"**Kindergartenkinder:** {antrag['Kindergartenkinder']}")
        col8.write(f"**Weitere Angaben:** {antrag['WeitereAngaben']}")

        col8.write("Empfehlung")

        if antrag["Prüfung"] == "Konflikt":
                wunschVon = antrag['WunschVon']
                wunschBis = antrag['WunschBis']
                mitarbeiterId = int(antrag['MitarbeiterId'])

                konfliktTage = logik.pruefe_konflikte(wunschVon, wunschBis, mitarbeiterId)
                analyse = logik.generiere_alternativeVorschlaege(wunschVon, wunschBis, konfliktTage, mitarbeiterId)

                print(konfliktTage)
                print(antrag['WunschVon'])
                print(wunschVon)
                print(analyse)
                
                st.write("Konflikttage:")
                for tag in analyse.konflikte:
                        st.write(f"- {tag}")

                st.write("Begründung:")
                st.warning(analyse.begruendung)

                st.write("Alternative Urlaubszeiträume:")
                for vorschlag in analyse.alternativvorschlaege:
                        st.write(f"{vorschlag.von} bis {vorschlag.bis}")


                if st.button("Genehmigen", key="Genehmigen_Konflikt"):
                        logik.aktualisiere_antrag(antrag["WunschID"], "genehmigt")
                if st.button("Ablehnen", key="Ablehnen_Konflikt"):
                        logik.aktualisiere_antrag(antrag["WunschID"], "abgelehnt")

                # Quelle For-Schleife mit Enumerate https://www.python-lernen.de/for-schleife.htm, abgerufen am 14.12.2026
                for i, vorschlag in enumerate(analyse.alternativvorschlaege):
                        if st.button(f"KI-Vorschlag übernehmen: {vorschlag.von} bis {vorschlag.bis}", key=f"vorschlag_{i}"):
                                st.session_state["ausgewaehlter_zeitraum"] = vorschlag


        else: st.success("Es gibt keine Konflikte")
                
        if st.button("Genehmigen", key="Genehmigen"):
                logik.aktualisiere_antrag(antrag["WunschID"], "genehmigt")
        if st.button("Ablehnen", key="Ablehnen"):
                logik.aktualisiere_antrag(antrag["WunschID"], "abgelehnt")

