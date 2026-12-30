# Rezepte

Rezeptsammlung mit kleiner Web-App: Portionsrechner, Teigrechner mit Bäckerprozenten, Zeitplan für Teige mit
Kalender-Export (.ics), Suche (auch nach Zutaten), Spickzettel (Nachschlagetabellen), Inspirationsliste. Die Rezepte erfasst der Agent aus Screenshots,
Texten und Links. Amerikanische Rezepte rechnet er dabei ins Deutsche um.

- Seite: https://pages.faigle.dev/Rezepte/ (GitHub Pages, öffentlich)
- Konzept und Entscheidungen: [`idee/BRIEF.md`](idee/BRIEF.md), [`idee/DECISIONS.md`](idee/DECISIONS.md)

## Aufbau

```
rezepte/<kategorie>/<id>.yaml   ein Rezept je Datei; Ordner = Kategorie (brot, teig, suess, herzhaft, bar)
spickzettel/<id>.yaml           Nachschlagetabelle (Verhältnisse, Garzeiten), ohne Portionen/Zeitplan
inspiration.yaml                Gerichte ohne Rezept („Name“ oder „Name | Link“)
app/                            statische App (index.html, app.js, style.css, Schriften)
build.py                        prüft alle YAML-Dateien und baut dist/ (App + data.json)
.github/workflows/pages.yml     baut bei jedem Push auf main und veröffentlicht auf GitHub Pages
```

```sh
./build.py --check     # nur prüfen
./build.py             # dist/ neu bauen
cd dist && python3 -m http.server 8096   # lokal ansehen
```

## Rezeptformat

```yaml
name: Ciabatta
untertitel: 80 % Wasser, v4          # kurz: Gerät, Version, Besonderheit
menge: {zahl: 1, einheit: Brot, mehrzahl: Brote, schritt: 0.5, geschaetzt: false}
teig: true                           # Bäckerprozente + Mehlangabe + Zeitplan
ballen: true                         # nur mit teig: Gesamtgewicht + Ballenzahl wählbar; menge.zahl = übliche Ballenzahl
zeit: 45                             # Minuten; bei Teig weglassen (Summe der Schritte)
zutaten:
  - [290, g, Mehl 550, {mehl: true}] # [Menge, Einheit, Name, Notiz…, {Optionen}]
  - [3, "", Eier]                    # Stück: Einheit leer
  - [null, "", "Salz, Pfeffer"]      # ohne Menge (wird nicht skaliert)
  - gruppe: Vanillecreme             # Zwischenüberschrift
schritte:
  - Kurzer Schritt als Text
  - {text: Gehen lassen, dauer: 90, ruhe: true}            # Wartezeit (kursiv)
  - {text: Gehen lassen, dauer: 45, spanne: [30, 60], ruhe: true}   # Anzeige „30–60 Min.“, geplant wird mit dauer
  - {text: "Ofen auf 220 °C vorheizen", kurz: Ofen vorheizen, dauer: 30, parallel: true}
notiz: Erfahrungen, Bewertung
hinweis: Unklarheit im Original, sichtbar oben im Rezept
quelle: https://…                    # oder Text
```

- Mengeneinheiten: `g`, `ml`, `cl`, `TL`, `EL`, `Pck.`, `Prise`, `Würfel`, `Blatt`, leer = Stück. Ab 1000 zeigt die App kg/l.
- Zeitplan (nur bei `teig: true`): Jeder Schritt braucht `dauer` (Minuten). `parallel` endet, wenn der nächste Schritt beginnt.
  Zeitangaben nicht in den `text` schreiben, die App zeigt `dauer` bzw. `spanne` links daneben.
- `ballen: true`: +/− ändert das Mehl in 250-g-Schritten, ein zweiter Regler die Ballenzahl. Das Teiggewicht ist die Summe
  der Gramm-Zutaten bis zur ersten `gruppe`. `{ballen}` in `text`/`kurz` wird zu „3 Ballen à 280 g“ (Text in Anführungszeichen).
- Kalender-Export: ein Termin je Gehzeit (`ruhe: true`) mit Erinnerung am Ende; die Schritte danach stehen in der Beschreibung.
- Frischhefe in Gramm angeben, die App zeigt die Würfel dazu (1 Würfel = 42 g).

## Spickzettelformat

```yaml
name: Reiskocher
untertitel: Wasser je Becher Getreide und Modus
spalten: [Sorte, "Getreide : Wasser", Modus]   # Text mit Doppelpunkt in Anführungszeichen
zeilen:
  - [Weißer Reis, "1 : 1¼", WHITE]               # je Zeile so viele Werte wie spalten
notiz: …
quelle: …
```

## Erfassen (Agent)

Rezepte und Spickzettel landen direkt auf `main`, Änderungen an App/Build per Pull Request. Regeln für Inhalt und Umrechnung
stehen im Skill `rezepte` des Agents.

Schriften: Newsreader und Young Serif (SIL Open Font License), lokal in `app/fonts/`.
