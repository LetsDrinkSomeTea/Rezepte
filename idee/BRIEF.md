# rezepte – Rezeptverwaltung

| | |
|---|---|
| Status | go → ~/work/rezepte |
| Modus | schnell |
| Phase | 3 Anforderungen (Bildschirme C35, bereit für Go) |
| Angelegt / zuletzt | 2026-12-17 / 2026-12-17 |

## Pitch
Einfache Rezeptsammlung aus Reel-Screenshots, Texten und Links. Der Agent erfasst und strukturiert (inkl. US→DE-Umrechnung),
die App zeigt an, skaliert Portionen und plant bei Teigrezepten Zeiten/Erinnerungen.

## Problem & Nutzer
- Problem: Rezepte verstreut (Screenshots, Reels, Links), unstrukturiert, US-Einheiten.
- Nutzer: User (ggf. Haushalt).
- Heute / Alternativen: Mealie, Tandoor (self-hosted, Docker), Paprika (App, kostenpflichtig).
  Beide können URL-Import + KI-Bildimport (Ergebnis muss geprüft werden), Skalierung; US→DE-Gewichtsumrechnung
  (Cups → g je Zutat) und Teig-Zeitplanung kann keiner richtig.
- Erfolg ist, wenn: Screenshot an Agent → Rezept in < 2 min sauber drin; Portionen per Klick; Teigplan → Termine im Kalender.

## Konzept
B (D1): Eigenbau statisch, Rezepte als YAML in git, Web-App (Portionsrechner, Teigplaner mit .ics), Agent erfasst + rechnet US→DE um (D4). Hosting als Werkbank-App /app/rezepte/ (D8), Repo LetsDrinkSomeTea/rezepte privat, Rezepte direkt pushen, Code per PR (D5, D9). MVP: Portionen, Teigplaner, Suche+Tags, Kochmodus (D7), ein Bild je Gericht (D6).

### Varianten Runde 1 (erledigt)
Varianten (Runde 1):
- A) Mealie/Tandoor (Docker Homelab), Agent importiert per API; Teigplan über Skill kalender.
- B) ⭐ Eigenbau statisch: Rezepte als YAML in git, kleine Web-App (Skalierung, Teig-Rückwärtsplaner, .ics/Kalender), Agent schreibt die Dateien.
- C) Eigenbau mit Backend (Editieren im UI, Fotos-Upload, Einkaufsliste) – wäre Mealie-Nachbau.

## Offene Fragen
- [ ] Variante, Hosting, Sichtbarkeit, Erinnerungsweg
