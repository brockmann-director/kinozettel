# Status Kinozettel HH

_Zuletzt aktualisiert: Sa 5.12.2026_

## Letzter Abgleich – 5.12.2026 (nachgeholt)
- Programm 5.–16.12. für **alle 17 Profilkinos** direkt von den Kinoseiten bzw. Buchungssystemen (602 Vorstellungen, 113 Titel). Kleinere Kinos meist bis Mi 9.12., danach nur Vorverkauf.
- Kalender, Vorschläge (fit/big/soon), Buddy-Tipps, Inhaltsangaben, Streaming-Check (Coyote vs. ACME jetzt leihbar ab 4,99 €; Hope noch nicht) erledigt.
- Werwulf: deutscher Kinostart 7.1.2027 bestätigt.
- Ausfälle davor: 26.11. nur teilweise, 3.12. komplett (Mac offline, Web-Abruf ohne Freigabe).

## Neu am 5.12.
- Rezepte für Zeise, Kinopolis, UCI, Astor, Elbe, Magazin, nestkino ergänzt → `docs/abgleich-rezepte.md`.
- Schanzenkino 73 heißt jetzt **nestkino** (über Cineville).
- `tools/build_programm.py` baut Programm aus Rohdaten.
- Supabase-Keepalive (GitHub Action alle 3 Tage) läuft, Testlauf erfolgreich.
- Wochenabgleich von Do 07:32 auf **Mi 10:07** verlegt (nächster Lauf 9.12.).

## Offen / Ideen
- **„Ausverkauft“-Anzeige** in den Apps: Buchungslink pro Vorstellung + Live-Status für Kinos mit Belegungsdaten (Savoy/Astor `workload`, CinemaxX/Holi `isSoldOut`, Kinopolis „% frei“, Passage `soldrate`). Live-Abfrage aus dem Browser braucht wegen CORS einen Proxy (z. B. Supabase Edge Function). Noch nicht entschieden.
- Fassungsangabe fehlt bei Cineville-Kinos, Elbe und Magazin (meist OmU).
