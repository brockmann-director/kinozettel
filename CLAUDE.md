# Kinozettel HH – Leitfaden für Claude

Jans Kino-Watchlist für Hamburger Programmkinos. Antworte Jan immer auf **Deutsch**. Keine erfundenen Fakten (Spielzeiten, Starttermine, Inhalte) – nur, was aus einer abgerufenen Quelle stammt; bei Unsicherheit klar sagen.

## Zwei Apps, ein Datenbestand
1. **Jans Claude-App** (privat): Claude-Artifact, Slug `3ea9f288-0712-4a04-9718-8366ec460b8e`.
   Daten in der Artifact-DB (Tools `db_get`/`db_write`, jede Änderung mit `ifVersion`):
   - `meta/programm` – Programm im Kompaktformat `{updatedAt, window{from,to}, year, note, t:[Titel], c:[Kinos], v:["","DF","OmU","OV"], r:"ti,ci,MMDD,HHMM,vi;…"}`
   - `meta/suggestions` – Vorschläge `{items:[{lane: fit|big|soon, title, director, year, where, why, running, deStart}]}`
   - `meta/availability` – freie Abende pro Tag (aus Kalendern)
   - `meta/profile` – Kinos, Regisseur:innen, Genres, Vorlieben
   - `meta/filme` – Inhaltsangaben (`items` + `extra`; `extra` beim Mergen immer als ganzes Array schicken)
   - `films/<id>` – Watchlist-Einträge inkl. `stream` (JustWatch-Check), `plans/*`
   Der Seitencode der Claude-App liegt nicht in diesem Repo.
2. **Buddy-App** (dieses Repo, GitHub Pages): https://brockmann-director.github.io/kinozettel/?k=TOKEN
   - `index.html` – statische App; Watchlists/Profile/Vormerkungen in Supabase (Projekt `kinozettel`), Zugriff nur über RPCs `kz_me`, `kz_add_film`, `kz_set_status`, `kz_save_profile`, `kz_plan`, `kz_unplan` mit dem öffentlichen Publishable Key
   - `data/programm.json` – `items` (title, cinema, date, time, version, optional load) + `tipps` (wie Vorschläge, aber **ohne** Jans Kalenderinfos)
   - `data/filme.json` – Inhaltsangaben `{t, d, y, s, a}`
   - `.github/workflows/keepalive.yml` – pingt Supabase 2× täglich mit Schreibzugriff (`kz_ping`, `sql/keepalive.sql`); schlägt der Lauf fehl, mailt GitHub

## Wöchentlicher Abgleich
Geplanter Task „Kinozettel Wochenabgleich“, mittwochs 10:07 (Europe/Berlin), läuft in Jans Claude-Session und braucht den **eingebauten Browser der Claude-Desktop-App** (Mac muss an sein). Ablauf und Kino-Rezepte: `docs/abgleich-rezepte.md`; Build: `python3 tools/build_programm.py ORDNER VON BIS "Notiz"`.
Schritte: Programm holen → bauen → `meta/programm` + `data/programm.json` → Kalender → Vorschläge/Tipps → Inhaltsangaben → Streaming-Check → `STATUS.md` → Push-Nachricht → nächsten Lauf anlegen.

## Regeln
- **Repo ist öffentlich:** keine privaten Kalenderdaten, keine Kalender-IDs/iCal-Links, keine persönlichen Link-Codes (`?k=…`), keine Supabase-`service_role`/Secret-Keys (nie anfordern oder nutzen).
- Persönliche Link-Codes gehen nur direkt an die jeweilige Person; der App-Link gehört nicht in Einladungstexte.
- Kinder- und Schulvorstellungen nicht ins Programm.
- Multiplexe nur: CinemaxX Dammtor, Astor Film Lounge HafenCity, Kinopolis HafenCity, UCI Mundsburg; sonst Programm- und kleine Kinos.
- Design: Akzentfarbe Gelb `#e8b04a` beibehalten.
- Commits mit `-c user.name="Claude" -c user.email="noreply@anthropic.com"`.

Aktueller Stand und offene Punkte: `STATUS.md`.
