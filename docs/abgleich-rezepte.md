# Programm-Abgleich: Rezepte pro Kino

Stand: 18.12.2026. Alle Rezepte laufen im **eingebauten Browser der Claude-Desktop-App** (javascript_tool auf der jeweiligen Seite).
Aus der Cloud-Shell sind die Seiten nicht erreichbar (Netz-Allowlist). Keine Zeiten erfinden; Kinder- und Schulvorstellungen weglassen.

Zwischenformat (eine Datei pro Kino, siehe `tools/build_programm.py`):
`Titel<TAB>MMDD HHMM FASSUNG [AUSLASTUNG];MMDD HHMM …` – Fassung DF/OmU/OV oder leer.

| Kino | Quelle | Wie |
|---|---|---|
| Savoy | premiumkino-API | `fetch('https://backend.premiumkino.de/v1/de/savoy/program')` (von savoy.premiumkino.de aus). `movies[]` + `performances[]` (begin, title-Präfix „OV:“/„OmeU“, `workload` = % gebucht, `seatCountLow`) |
| Astor Film Lounge HafenCity | premiumkino-API | wie Savoy, Slug `hamburg` (Seite hamburg.premiumkino.de) |
| Abaton | abaton.de/page.pl?prog | `document.body.innerText`: Tageszeilen „FREITAG 27.11.“, dann `HH:MM` / Titel / optional `– Label –` / „Saal – Fassung“. Nur ca. eine Woche, neue Woche ab Dienstag |
| CinemaxX Dammtor (1206), Holi (1203) | cinemaxx.de-API | `/api/microservice/showings/cinemas/{id}/films?showingDate=YYYY-MM-DDT00:00:00&minEmbargoLevel=3&includesSession=true&includeSessionAttributes=true` pro Tag; `filmTitle`, `sessions[].startTime`, Attribut `Language` (german → DF), `isSoldOut` |
| Zeise | zeise.de/tagesprogramm/YYYY-MM-DD | pro Tag fetch + DOMParser; `.tagesprogramm` → `.field--name-start` (Zeit), `h2 a` (Titel), `[class^=show-feature-]` (OmU/OV), `.field--name-genre` (Kinderfilm/Familienfilm raus). /programm ist leer |
| Kinopolis HafenCity | kinopolis.de/hh/programm | `section.movie` (data-fsk 0 = raus), Titel `h2 a`; je Film `.prog-nav__item`-Labels (Heute/Morgen/„So. 20.12.“) ↔ `.prog-day__wrapper` per Index (nur Tage, an denen der Film läuft); zusätzlich `/hh/programm/woche-2`; je `.prog2__cont`: `.prog2__time`, `.tech__icon`-Klassen (ov/omu), `.prog2__scale` „86% frei“. Nur ca. 5 Tage |
| UCI Mundsburg | uci-kinowelt.de/kinoprogramm/hh-mundsburg/52/list | Vorstellungsansicht; je `table` die letzte davorliegende `h2` als Filmtitel nehmen (`compareDocumentPosition`), Zeilen mit „05. Dez“, Zeiten in `a.badge-performance` (Text enthält OV/OmU). Seite 2–3 s nachladen lassen |
| Passage | das-passage.de/index.php/PID/3570.html | schema.org-Microdata: `[itemtype$=ScreeningEvent]` → `itemref` …_name (Titel), `time[datetime]`, `[itemprop=description]` („Untertitel“ → OmU, „Original“ → OV), Link-Klasse `soldrate-…` |
| 3001, Studio, Metropolis, B-Movie, FilmRaum, nestkino | cineville.de/de-DE/kinos/{slug} | Seite laden (client-gerendert!), `innerText` ab „ab 23:00“: Tageslabels Heute/Morgen/Wochentag oder „(14-12)“ bzw. „(1-1)“ (Tag/Monat auch einstellig!), dann `HH:MM` + Titel. Slugs: hamburg-3001-kino, hamburg-studio-kino, hamburg-metropolis-kino, hamburg-b-movie, hamburg-filmraum, nestkino. Keine Fassungsangabe |
| nestkino (früher Schanzenkino 73) | Cineville, Slug `nestkino` | siehe oben |
| Elbe | elbe-kino.de (Startseite) | HTML per fetch, Regex auf `Titel, Wochentag, D. Monat,</span> … HH:MM`. Keine Fassung |
| Magazin | kinoprogramm.com/kino/hamburg/magazin-32445 | eigene Seite ohne Programm; Aggregator-Seite per get_page_text lesen |

Fallback ohne Browser (braucht Freigabe für WebFetch): das-passage.de (s. o.), kinoprogramm.com-Kinoseiten, wasgehtinhamburg.de (nur heute vollständig).
