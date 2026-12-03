from datetime import date, timedelta
import sqlite3 
import json
from pydantic import BaseModel
from ollama import chat

# Quelle https://www.python-lernen.de/sqlite-vorgehensweise.htm, abgerufen am 21.11.2026
# Quelle https://www.python-lernen.de/sqlite-insert-into-datensatz-speichern.htm, abgerufen am 21.11.2026
# Insert Spalten Quelle https://www.w3schools.com/sql/sql_insert.asp, abgerufen am 22.11.2026
# Quelle Mehrfachzuweisung https://mariuzka.github.io/amp_page/06/amp06a_03_exkurs_mehrfachzuweisung.html, abgerufen am 23.11.2026



def datenbank_initialisieren():

    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()

    # Tabelle 1 Mitarbeiter
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS mitarbeiter (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, 
            danr TEXT NOT NULL,
            orgaEinheit TEXT NOT NULL, 
            rollenId INTEGER NOT NULL,
            quotengruppeId INTEGER NOT NULL,
            FOREIGN KEY (rollenId) REFERENCES rolle(id)
            FOREIGN KEY (quotengruppeId) REFERENCES quotengruppe(id)
        )
    """)

    # Tabelle 2 Rolle
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS rolle (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rollenname TEXT NOT NULL
        )
    """)

    # Tabelle 3 Urlaubsanpruch
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS urlaubsanspruch (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mitarbeiterId INTEGER NOT NULL,
            jahr INTEGER NOT NULL, 
            grundurlaub INTEGER NOT NULL, 
            formelurlaub INTEGER NOT NULL,
            nachtzusatzurlaub INTEGER NOT NULL, 
            schwerbehindertenzusatzurlaub INTEGER NOT NULL, 
            FOREIGN KEY (mitarbeiterId) REFERENCES mitarbeiter(id)
        )
    """)

    # Tabelle 4 Urlaubsschluessel
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS urlaubsschluessel (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mitarbeiterId INTEGER NOT NULL,
            urlaubsschluesselnr TEXT NOT NULL, 
            jahr INTEGER NOT NULL,
            sommer_winter TEXT NOT NULL,
            zeitraumVon DATE,
            zeitraumBis DATE, 
            FOREIGN KEY (mitarbeiterId) REFERENCES mitarbeiter(id)
        )
    """)

    # Tabelle 5 Urlaubswunsch
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS urlaubswunsch (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mitarbeiterId INTEGER NOT NULL,
            partner BOOLEAN DEFAULT 0,
            schulpflichtigeKinder BOOLEAN DEFAULT 0,
            kindergartenKinder BOOLEAN DEFAULT 0,
            weitereAngaben TEXT, 
            geanderterUrlaubsteil TEXT NOT NULL,
            wunschVon1 DATE NOT NULL,
            wunschBis1 DATE NOT NULL,
            prio1 INTEGER,
            status1 TEXT NOT NULL,
            wunschVon2 DATE,
            wunschBis2 DATE,
            prio2 INTEGER,
            status2 TEXT,
            wunschVon3 DATE,
            wunschBis3 DATE,
            prio3 INTEGER,
            status3 TEXT,
            FOREIGN KEY (mitarbeiterId) REFERENCES mitarbeiter(id)
        )
    """)

    # Tabelle 6 Quotengruppe
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS quotengruppe (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quotengruppenName TEXT NOT NULL,
            montag INTEGER NOT NULL,
            dienstag INTEGER NOT NULL,
            mittwoch INTEGER NOT NULL,
            donnerstag INTEGER NOT NULL,
            freitag INTEGER NOT NULL,
            samstag INTEGER NOT NULL,
            sonntag INTEGER NOT NULL,
            feiertag INTEGER NOT NULL
        )
    """)

    # Tabelle 7 Feiertag
    zeiger.execute("""
        CREATE TABLE IF NOT EXISTS feiertag (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            datum DATETIME NOT NULL,
            name INTEGER NOT NULL
        )
    """)


    # Testdaten anlegen
    # Mehrere Testdaten anlegen - Quelle https://www.python-lernen.de/sqlite-insert-into-executemany.htm, abgerufen am 22.11.2026
    #                             Quelle https://docs.streamlit.io/develop/api-reference/connections/st.connections.snowflakeconnection, abgerufen am 22.11.2026


    # 1. Tabelle Mitarbeiter
    # Prüfen, ob Daten vorhanden sind, wenn Nein (0) dann Daten hinzufügen
    # fetchone - holt 1. Wert - Quelle https://www.python-lernen.de/sqlite-datenbank-auslesen.htm?q=fetch, abgerufen am 22.11.2026
    zeiger.execute("SELECT COUNT(*) FROM mitarbeiter")
    if zeiger.fetchone()[0] == 0:
        testMitarbeiter = [("PersonA", "A12345", "Lichtenberg", 1, 1), 
                            ("PersonB", "B34567", "Marzahn", 1, 2), 
                            ("PersonC", "C56789", "Weißensee", 2, 1),
                            ("PersonD", "D78901", "Adlershof", 1, 2)]

        zeiger.executemany("""INSERT INTO mitarbeiter (name, danr, orgaEinheit, rollenId, quotengruppeId) VALUES (?,?,?,?,?)""", testMitarbeiter)

    verbindung.commit()


    # 2. Tabelle Rolle
    testRolle = [('Fahrpersonal',), 
                ('Urlaubsplaner',)]

    zeiger.executemany("""INSERT INTO rolle (rollenname) VALUES (?)""", testRolle)

    verbindung.commit()


    # 3. Tabelle Urlaubsanspruch
    testUrlaubsanspruch = [(1, '2026', '30', '0', '1', '1'), 
                      (1, '2027', '30', '1', '0', '0'), 
                      (2, '2027', '30', '0', '0', '0'),
                      (3, '2027', '30', '0', '0', '0'),
                      (4, '2027', '30', '1', '0', '1')]

    zeiger.executemany("""INSERT INTO urlaubsanspruch (mitarbeiterId, jahr, grundurlaub, formelurlaub, nachtzusatzurlaub, schwerbehindertenzusatzurlaub)
                            VALUES (?,?,?,?,?,?)""", testUrlaubsanspruch)

    verbindung.commit()


   # 4. Tabelle Urlaubsschluessel
    zeiger.execute("SELECT COUNT(*) FROM urlaubsschluessel")
    if zeiger.fetchone()[0] == 0:
        testUrlaubsschluessel = [(1, 'abc','2027', 'sommer', '2027-06-16', '2027-06-26'), 
                        (1, 'abc', '2027', 'winter', '2027-01-15', '2027-01-24'),
                        (2, 'xh7', '2027', 'sommer', '2027-06-27', '2027-07-05')]

        zeiger.executemany("""INSERT INTO urlaubsschluessel (mitarbeiterId, urlaubsschluesselnr, jahr, sommer_winter, zeitraumVon, zeitraumBis)
                            VALUES (?,?,?,?,?,?)""", testUrlaubsschluessel)

    verbindung.commit()

    # 5. Tabelle Urlaubswunsch
    zeiger.execute("SELECT COUNT(*) FROM urlaubswunsch")
    if zeiger.fetchone()[0] == 0:
        testUrlaubswunsch = [(2, True, True, False, "", "", "2027-05-15", "2027-05-25", "1", "genehmigt", "", "", "", "", "", "", "", ""), 
                        (3, True, False, False, "", "", "2027-05-15", "2027-05-19", "1", "genehmigt", "", "", "", "", "", "", "", ""),]
        
        zeiger.executemany("""INSERT INTO urlaubswunsch (mitarbeiterId, partner, schulpflichtigeKinder, kindergartenKinder, weitereAngaben,
                                    geanderterUrlaubsteil, wunschVon1, wunschBis1, prio1, status1, wunschVon2, wunschBis2, prio2, status2,
                                    wunschVon3, wunschBis3, prio3, status3)
                                    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", testUrlaubswunsch)
        
    verbindung.commit()

    # 6. Tabelle Quotengruppe
    zeiger.execute("SELECT COUNT(*) FROM quotengruppe")
    if zeiger.fetchone()[0] == 0:
        testQuotengruppe = [('Quote1_Lichtenberg', 0.08, 0.08, 0.08, 0.08, 0.08, 0.10, 0.15, 0.15), 
                        ('Quote1_Marzahn', 0.05, 0.05, 0.05, 0.05, 0.05, 0.8, 0.12, 0.12),
                        ('Quote1_Weissensee', 0.05, 0.05, 0.05, 0.05, 0.05, 0.8, 0.12, 0.12),
                        ('Quote1_Adlershof', 0.08, 0.08, 0.08, 0.08, 0.08, 0.10, 0.15, 0.15)]
        
        zeiger.executemany("""INSERT INTO quotengruppe (quotengruppenName, montag, dienstag, mittwoch, donnerstag, freitag, samstag, sonntag, feiertag)
                                VALUES (?,?,?,?,?,?,?,?,?)""", testQuotengruppe)
        
    verbindung.commit()

    # 7. Tabelle Feiertag
    # Quelle Feiertage 2027 https://www.berlin.de/tourismus/infos/1887651-1721039-feiertage-schulferien.html, abgerufen 24.11.2026
    zeiger.execute("SELECT COUNT(*) FROM feiertag")
    if zeiger.fetchone()[0] == 0:
        testFeiertag = [('2027-01-01', 'Neujahr'), 
                        ('2027-03-08', 'Frauentag'),
                        ('2027-03-26', 'Karfreitag'),
                        ('2027-03-29', 'Ostermontag'),
                        ('2027-05-01', 'Tag der Arbeit'),
                        ('2027-05-06', 'Christi Himmelpfad'),
                        ('2027-05-17', 'Pfingstmontag'),
                        ('2027-10-03', 'Tag der deutschen Einheit'),
                        ('2027-03-26', 'Karfreitag'),
                        ('2027-12-25', '1. Weihnachtsfeiertag'),
                        ('2027-12-26', '2. Weihnachtsfeiertag')]
        
        zeiger.executemany("""INSERT INTO feiertag (datum, name)
                                VALUES (?,?)""", testFeiertag)
        
    verbindung.commit()

    verbindung.close()



# Funktionen - Quelle https://www.python-lernen.de/funktionen-in-python.htm, abgerufen am 22.11.2026
# Datenbank auslesen - Quelle https://www.python-lernen.de/sqlite-datenbank-auslesen.htm?q=select, abgerufen am 22.11.2026
# fetchall() bzw. fetchone() / abholen der Daten https://www.python-lernen.de/sqlite-datenbank-auslesen.htm?q=fetch, abgerufen am 22.11.2026

# Mitarbeitername aus Datenbank
def lade_mitarbeiternamen() -> list:
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT name FROM mitarbeiter ORDER BY name")
    ergebnis = [zeile[0] for zeile in zeiger.fetchall()]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Anzahl der Mitarbeiter pro Hof aus Datenbank
def lade_AnzahlMitarbeitendeProHof(orgaEinheit):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT COUNT(*) FROM mitarbeiter WHERE orgaEinheit = ?", (orgaEinheit,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# MitarbeiterId aus Datenbank
def lade_mitarbeiterId(name):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT id FROM mitarbeiter WHERE name = ?", (name,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Dienstausweisnummer aus Datenbank
def lade_dienstausweisnummer(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT danr FROM mitarbeiter WHERE id = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Organisationseinheit aus Datenbank
def lade_organisationseinheit(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT orgaEinheit FROM mitarbeiter WHERE id = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Urlaubsanspruch Grundurlaub aus Datenbank
def lade_grundurlaub(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT grundurlaub FROM urlaubsanspruch WHERE mitarbeiterId = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Urlaubsanspruch Formelurlaub aus Datenbank
def lade_formelurlaub(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT formelurlaub FROM urlaubsanspruch WHERE mitarbeiterId = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Urlaubsanspruch Nachtzusatzurlaub aus Datenbank
def lade_nachtzusatzurlaub(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT nachtzusatzurlaub FROM urlaubsanspruch WHERE mitarbeiterId = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Urlaubsanspruch Schwerbehindertenzusatzurlaub aus Datenbank
def lade_schwerbehindertenzusatzurlaub(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT schwerbehindertenzusatzurlaub FROM urlaubsanspruch WHERE mitarbeiterId = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Urlaubsschluessel aus Datenbank
def lade_urlaubsschluesselnr(mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT urlaubsschluesselnr FROM urlaubsschluessel WHERE mitarbeiterId = ?", (mitarbeiterId,))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Sommerzeitraum aus Datenbank
def lade_sommerzeitraum(mitarbeiterId, jahr, sommer):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT zeitraumVon, zeitraumBis FROM urlaubsschluessel WHERE mitarbeiterId = ? AND jahr = ? AND sommer_winter = ? ", (mitarbeiterId, jahr, sommer))
    ergebnis = zeiger.fetchall()
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Winterzeitraum aus Datenbank
def lade_winterzeitraum(mitarbeiterId, jahr, winter):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT zeitraumVon, zeitraumBis FROM urlaubsschluessel WHERE mitarbeiterId = ? AND jahr = ? AND sommer_winter = ?", (mitarbeiterId, jahr, winter))
    ergebnis = zeiger.fetchall()
    print(ergebnis)
    verbindung.close()
    return ergebnis


### Konflikterkennung am Beispiel der Mindestbesetzung / Quotenköpfe ###

# Ermitteln der Mitarbeiteranzahl und der Prozentzahl pro Quotengrupe
def ermittlung_quote_mitarbeiteranzahl_prozent(kalendertag, mitarbeiterId):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute(f"""SELECT q.id, q.quotengruppenName, COUNT(m.id), q.{ermittlung_wochentag_feiertag(kalendertag)}
                    FROM mitarbeiter m JOIN quotengruppe q
                    ON m.quotengruppeId = q.id
                    WHERE q.id = (
                        SELECT quotengruppeId
                        FROM mitarbeiter
                        WHERE id = ?)
                    GROUP BY q.id """, (mitarbeiterId,))
    ergebnis = zeiger.fetchall()
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Ermitteln des Wochentages / Feiertages zur Nutzung der richtigen Spalte für die Prozente der Quote
def ermittlung_wochentag_feiertag(kalendertag):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("SELECT COUNT(*) FROM feiertag WHERE datum = ?", (kalendertag,))
    if zeiger.fetchone()[0] > 0:
        return "feiertag"
    # Quelle weekday https://www.python-lernen.de/python-modul-datetime.htm?q=weekday, abgerufen am 24.11.2026
    # montag = 0, dienstag = 1, ...
    wochentage = ["montag", "dienstag", "mittwoch", "donnerstag", "freitag", "samstag", "sonntag"]
    return wochentage[kalendertag.weekday()]

# Maximale Urlaubstage
def ermittlung_anzahlUrlaubstage(quotenId, kalendertag):
    verbindung = sqlite3.connect("urlaubsplanung.db")
    zeiger = verbindung.cursor()
    zeiger.execute("""SELECT COUNT(*) 
                FROM urlaubswunsch u JOIN mitarbeiter m
                ON u.mitarbeiterId = m.id
                WHERE m.quotengruppeId = ? AND (
                ((? BETWEEN wunschVon1 AND wunschBis1) AND status1 = 'genehmigt') OR
                ((? BETWEEN wunschVon2 AND wunschBis2) AND status2 = 'genehmigt') OR
                ((? BETWEEN wunschVon3 AND wunschBis3) AND status3 = 'genehmigt'))""", (quotenId, kalendertag, kalendertag, kalendertag))
    ergebnis = zeiger.fetchone()[0]
    print(ergebnis)
    verbindung.close()
    return ergebnis

# Berechnung Quotenköpfe, die Maximum in den Urlaub gehen dürfen
def berechnung_quotenkoepfe(anzahlMitarbeiter, prozent):
    quotenkoepfe = round(anzahlMitarbeiter * prozent)
    return quotenkoepfe


# Maximale Urlaubstage
def pruefe_konflikte(von, bis, mitarbeiterId):
    konflikte = []

    if von is None or bis is None:
        return konflikte

    kalendertag = von
    while kalendertag <= bis:

        ergebnis = ermittlung_quote_mitarbeiteranzahl_prozent(kalendertag, mitarbeiterId)

        # Ergebnisse der SQL Abfrage für jede einzelne Quotengruppe mit Anzahl und Prozent
        for teilergebnis in ergebnis:
            quotenId = teilergebnis[0]
            quotenName = teilergebnis[1]
            anzahlMitarbeiter = teilergebnis[2]
            prozent = teilergebnis[3]

            # Berechnung Quotenköpfe, wie viele Maximum in den Urlaub gehen dürfen
            quotenkoepfe = berechnung_quotenkoepfe(anzahlMitarbeiter, prozent)

            # Ermittlung der Urlaubstage innerhalb der Quotengruppe
            anzahlUrlaubstageGenehmigt = ermittlung_anzahlUrlaubstage(quotenId, kalendertag)

            if quotenkoepfe < anzahlUrlaubstageGenehmigt:
                konflikte.append({
                    "quotenId": quotenId,
                    "quotenName": quotenName,
                    "quotenkoepfe": quotenkoepfe,
                    "genehmigteUrlaube": anzahlUrlaubstageGenehmigt,
                    "kalendertag": kalendertag,
                    "konflikt": "Konflikt"
            })  
        kalendertag += timedelta(days=1)  
    return konflikte


def berechne_alternativeZeitraeume(von, bis, mitarbeiterId):
    alternativeZeitraeume = []
    dauer = (bis - von).days + 1

    # Suche nach Alternativen in zunehmendem Abstand
    for abstand in range(1, 366):

        # Zeitraum vor und nach dem Wunschzeitraum
        alternativen = [
            # Nach dem Wunschzeitraum
            (bis + timedelta(days=abstand),
             bis + timedelta(days=abstand + dauer - 1)),

            # Vor dem Wunschzeitraum
            (von - timedelta(days=abstand + dauer - 1),
             von - timedelta(days=abstand))
        ]

        for alternativeVon, alternativeBis in alternativen:

            # Nur innerhalb des Jahres 2027 suchen
            if (alternativeVon < date(2027, 1, 1) or alternativeBis > date(2027, 12, 31)):
                continue

            # Tatsächliche Konfliktprüfung über die Datenbank
            konflikte = pruefe_konflikte(alternativeVon,alternativeBis,mitarbeiterId)

            if not konflikte:
                alternativeZeitraeume.append((alternativeVon, alternativeBis))

            # Nur zwei Alternativen zurückgeben
            if len(alternativeZeitraeume) == 2:
                return alternativeZeitraeume

    return alternativeZeitraeume


### Vorschlag Alternativzeitraum mittels KI ###

# Quelle https://ollama.com/blog/structured-outputs, abgerufen am 30.11.2026

def generiere_alternativeVorschlaege(von, bis, konfliktTage, mitarbeiterId):
    alternativeZeitraeume = berechne_alternativeZeitraeume(von, bis, mitarbeiterId)
    
    prompt = f"""
    Du bist ein KI-Assistent für die Jahresurlaubsplanung im Folgejahr des Fahrpersonals und 
    unterstützt den Urlaubsplaner bei der Konfliktlösung.

    Der gewünschte Urlaubszeitraum des Fahrpersonals ist:
    Von: {von}
    Bis: {bis}

    Folgende Konflikttage wurden vom System festgestellt:
    {konfliktTage}

    Bereits berechnete Alternativzeiträume, die keine Konflikte aufweisen, sind:
    {alternativeZeitraeume}

    Deine Aufgaben:
    1. Fasse die Konflikte übersichtlich zusammen.
    2. Begründe, warum der gewünschte Zeitraum problematisch ist.
    3. Es wurden alternative Zeiträume berechnet, die keine Konflikte aufweisen. Gib zwei davon unverändert aus.
    4. Erfinde keine eigenen Alternativzeiträume, sondern nutze nur die berechneten.
    5. Gib die Alternativzeiträume in der Form "YYYY-MM-DD bis YYYY-MM-DD" aus.
    6. Gib die Begründung in einem Satz aus.
    """

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format=Urlaubsanalyse.model_json_schema()
    )

    # JSON validieren und in Pydantic-Objekt umwandeln
    ergebnis = Urlaubsanalyse.model_validate_json(
        response.message.content
    )

    ergebnis.konflikte = [
        str(konflikt["kalendertag"])
        for konflikt in konfliktTage
    ]

     # Python-Ergebnisse übernehmen
    ergebnis.alternativvorschlaege = [
        Alternativvorschlag(von=start, bis=ende)
        for start, ende in alternativeZeitraeume
    ]

    return ergebnis

class Alternativvorschlag(BaseModel):
    von: date
    bis: date

class Urlaubsanalyse(BaseModel):
    analyse: str
    konflikte: list[str]
    begruendung: str
    alternativvorschlaege: list[Alternativvorschlag]
   
