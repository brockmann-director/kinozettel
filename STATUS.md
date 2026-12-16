# Status Kinozettel HH

_Zuletzt aktualisiert: Mi 16.12.2026_

## Abgleich 16.12.2026 – ausgefallen
- Mac um 10:07 offline, Web-Abruf ohne Freigabe nicht möglich. Programm steht weiter auf dem 9.12. (ab 17.12. fast nur Dune 3/Avengers). Notiz in der App gesetzt, Jan per Push informiert. Von Hand nachholen.

## Abgleich 9.12.2026 – vollständig (von Hand nachgeholt, 10:15)
- Automatischer Lauf um 10:07 lief ohne Mac nur teilweise; danach von Hand komplett über den Browser.
- 887 Vorstellungen, 106 Titel, 16 Kinos (B-Movie ohne Termine). Kalender, Vorschläge, Tipps, Inhaltsangaben aktualisiert.
- UCI: Dune 3/Avengers fehlen (Seite listet sie mit doppelten Überschriften, Rezept filtert sie raus) – beim nächsten Lauf prüfen.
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
