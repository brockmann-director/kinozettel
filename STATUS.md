# Status Kinozettel HH

_Zuletzt aktualisiert: Mi 23.12.2026 (10:15)_

## Abgleich 23.12.2026 – vollständig (von Hand um 10:14 nachgeholt)
- Automatischer Lauf um 10:07 ohne Mac ausgefallen, kurz danach von Jan von Hand gestartet.
- 1451 Vorstellungen, 95 Titel, 16 Kinos (B-Movie ohne Termine), Zeitraum 23.12.–5.1.
- **Jahreswechsel:** `tools/build_programm.py` kann jetzt Zeiträume über Silvester (VON > BIS, z. B. 1223 0105); Januardaten bekommen das Folgejahr. Die App-Seite rechnet im Kompaktformat schon selbst (`md < window.from` → Jahr + 1), `year` bleibt das Startjahr.
- Cineville: Datumslabels nach einer Woche sind „(1-1)“ mit einstelligen Zahlen – Regex muss `\d{1,2}` nehmen (Metropolis bis 4.1. drin).
- Kalender, Vorschläge/Tipps, 8 Inhaltsangaben (Faust im Nacken, Krampus, Der unsichtbare Dritte, Big Lebowski, Metropolis 1927, Lost Boys, Carrie, Zauberer von Oz), Streaming (Primetime ab 24.12., Digger ab 28.12. bei maxdome; Hope weiter nicht im Stream).
- Nächster Lauf: Mi 30.12. 10:07.

## Abgleich 18.12.2026 – vollständig (von Hand nachgeholt)
- Alle 17 Kinos über den Browser: 1310 Vorstellungen, 95 Titel, Zeitraum 18.–29.12. Abaton, Passage, Zeise und die Cineville-Kinos haben meist nur Termine bis 23./24.12., Magazin (kinoprogramm.com, nur 7 Tage sichtbar) bis 24.12.
- UCI-Rezept repariert: Filmtitel = letzte `h2` vor der jeweiligen Tabelle → Dune 3 und Avengers sind jetzt dabei.
- Kinopolis: Datumslabels „So. 20.12.“ korrekt als MMDD lesen (Monat = Zeichen 7–8, Tag = 4–5); Programm über `/hh/programm` + `/woche-2`, Wochen werden pro Film über `.prog-nav__item` zugeordnet.
- Kalender → meta/availability (18.–29.12.), Vorschläge/Tipps neu, 7 Inhaltsangaben (Blue Velvet, Das Boot DC, Miller's Crossing, Misery, The Sadness, Lebewohl meine Konkubine, Das Fenster zum Hof).
- Streaming: Primetime ab 24.12. und Digger ab 28.12. zum Kauf bei maxdome (laut JustWatch), Hope weiter nicht verfügbar.
- Für Wiederholungen/Neue Filme ohne belegbare Quelle (z. B. Fjord, The Only Living Pickpocket) keine Inhaltsangabe angelegt.

## Abgleich 16.12.2026 – ausgefallen
- Mac um 10:07 offline, Web-Abruf ohne Freigabe nicht möglich. Programm steht weiter auf dem 9.12. (ab 17.12. fast nur Dune 3/Avengers). Notiz in der App gesetzt, Jan per Push informiert. Von Hand nachholen.

## Abgleich 9.12.2026 – vollständig (von Hand nachgeholt, 10:15)
- Automatischer Lauf um 10:07 lief ohne Mac nur teilweise; danach von Hand komplett über den Browser.
- 887 Vorstellungen, 106 Titel, 16 Kinos (B-Movie ohne Termine). Kalender, Vorschläge, Tipps, Inhaltsangaben aktualisiert.
- UCI: Dune 3/Avengers fehlten (am 18.12. behoben).
- Ohne Browser taugt der Web-Abruf nur für Passage, Zeise, Holi; Abaton und Savoy kommen dort nur als alte Kopien, 3001 lieferte verdrehte Daten.

## Supabase (9.12.)
- Projekt wurde am 9.12. trotz Lese-Ping (alle 3 Tage, HTTP 200) pausiert; Jan hat es wieder gestartet.
- Neu: `sql/keepalive.sql` (Tabelle `kz_heartbeat`, RPC `kz_ping`), von Jan ausgeführt. Keepalive läuft 2× täglich mit Schreibzugriff, Testlauf am 9.12. erfolgreich. Schlägt er fehl, mailt GitHub.

## Neu am 5.12.
- Rezepte für Zeise, Kinopolis, UCI, Astor, Elbe, Magazin, nestkino ergänzt → `docs/abgleich-rezepte.md`.
- Schanzenkino 73 heißt jetzt **nestkino** (über Cineville).
- `tools/build_programm.py` baut Programm aus Rohdaten.
- Wochenabgleich von Do 07:32 auf **Mi 10:07** verlegt.

## Offen / Ideen
- **„Ausverkauft“-Anzeige** in den Apps: Buchungslink pro Vorstellung + Live-Status für Kinos mit Belegungsdaten (Savoy/Astor `workload`, CinemaxX/Holi `isSoldOut`, Kinopolis „% frei“, Passage `soldrate`). Live-Abfrage aus dem Browser braucht wegen CORS einen Proxy (z. B. Supabase Edge Function). Noch nicht entschieden.
- Fassungsangabe fehlt bei Cineville-Kinos, Elbe und Magazin (meist OmU).
