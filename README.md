# Rezepte

Rezeptsammlung mit kleiner Web-App: Portionsrechner, Teigrechner mit Bäckerprozenten, Zeitplan für Teige mit
Kalender-Export (.ics), Suche (auch nach Zutaten), Inspirationsliste. Die Rezepte erfasst der Agent aus Screenshots,
Texten und Links. Amerikanische Rezepte rechnet er dabei ins Deutsche um.

- App: https://agent.faigle.dev/app/rezepte/ (Werkbank, nur im Heimnetz/VPN)
- Konzept und Entscheidungen: [`idee/BRIEF.md`](idee/BRIEF.md), [`idee/DECISIONS.md`](idee/DECISIONS.md)

## Aufbau

```
rezepte/<kategorie>/<id>.yaml   ein Rezept je Datei; Ordner = Kategorie (brot, suess, herzhaft, bar)
inspiration.yaml                Gerichte ohne Rezept („Name“ oder „Name | Link“)
app/                            statische App (index.html, app.js, style.css, Schriften)
build.py                        prüft alle YAML-Dateien und baut dist/ (App + data.json)
compose.yml, nginx.conf         nginx liefert dist/ auf 127.0.0.1:8095 aus
```

```sh
./build.py --check     # nur prüfen
./build.py             # dist/ neu bauen (atomar), die laufende App zeigt sofort den neuen Stand
docker compose up -d   # Webserver
```

## Rezeptformat

```yaml
name: Ciabatta
untertitel: 80 % Wasser, v4          # kurz: Gerät, Version, Besonderheit
menge: {zahl: 1, einheit: Brot, mehrzahl: Brote, schritt: 0.5, geschaetzt: false}
teig: true                           # Bäckerprozente + Mehlangabe + Zeitplan
zeit: 45                             # Minuten; bei Teig weglassen (Summe der Schritte)
zutaten:
  - [290, g, Mehl 550, {mehl: true}] # [Menge, Einheit, Name, Notiz…, {Optionen}]
  - [3, "", Eier]                    # Stück: Einheit leer
  - [null, "", "Salz, Pfeffer"]      # ohne Menge (wird nicht skaliert)
  - gruppe: Vanillecreme             # Zwischenüberschrift
schritte:
  - Kurzer Schritt als Text
  - {text: Gehen lassen, dauer: 90, ruhe: true}            # Wartezeit (kursiv)
  - {text: "Ofen auf 220 °C vorheizen", kurz: Ofen vorheizen, dauer: 30, parallel: true}
notiz: Erfahrungen, Bewertung
hinweis: Unklarheit im Original, sichtbar oben im Rezept
quelle: https://…                    # oder Text
```

- Mengeneinheiten: `g`, `ml`, `cl`, `TL`, `EL`, `Pck.`, `Prise`, `Würfel`, `Blatt`, leer = Stück. Ab 1000 zeigt die App kg/l.
- Zeitplan (nur bei `teig: true`): Jeder Schritt braucht `dauer` (Minuten). `parallel` endet, wenn der nächste Schritt beginnt.
- Frischhefe in Gramm angeben, die App zeigt die Würfel dazu (1 Würfel = 42 g).

## Erfassen (Agent)

Rezepte landen direkt auf `main`, Änderungen an App/Build per Pull Request. Regeln für Inhalt und Umrechnung
stehen im Skill `rezepte` des Agents.

Schriften: Newsreader und Young Serif (SIL Open Font License), lokal in `app/fonts/`.
