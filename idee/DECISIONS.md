# Entscheidungen – rezepte

<!-- Neueste unten. -->

## D1 – Fertige Lösung oder Eigenbau? (2026-12-17, Phase 2)
- Optionen: A) Mealie im Homelab + API-Import  B) Eigenbau statisch (YAML in git + Web-App)  C) Eigenbau mit Backend
- Empfehlung: B – Erfassung/Umrechnung macht ohnehin der Agent; App braucht nur Anzeige, Skalierung, Teigplaner (den kann keine fertige Lösung)
- **Wahl: B**

## D2 – Hosting (2026-12-17, Phase 4)
- Optionen: Docker Homelab / GitHub Pages privat (Pro) / Pages öffentlich / VPS
- Empfehlung: Docker Homelab – privat, keine Urheberrechtsfrage
- **Wahl: Docker Homelab**

## D3 – Teig-Erinnerungen (2026-12-17, Phase 3)
- Optionen: .ics-Knopf in der App / über Agent in Google-Kalender / Browser-Timer
- **Wahl: .ics-Knopf** (Zielzeit → Schritte rückwärts → Termine mit Alarm)

## D4 – US→DE (2026-12-17, Phase 3)
- **Wahl: nur DE speichern**, Agent rechnet beim Erfassen um (Cups→g je Zutat, °F→°C, Zutatennamen), Original-Link als Quelle

## D5 – Repo (2026-12-17, Phase 4)
- Optionen: Bot-Account privat / User-Account privat mit PRs / User-Account mit Direktpush-Ausnahme
- Empfehlung: Bot-Account privat
- **Wahl: LetsDrinkSomeTea/rezepte (privat), Ausnahme: Agent darf direkt pushen** (Umfang der Ausnahme bei Go festlegen: nur Rezeptdateien vs. alles)

## D6 – Bilder (2026-12-17, Phase 3)
- **Wahl: ein komprimiertes Bild vom Gericht**, Original-Screenshots werden nicht abgelegt

## D7 – MVP-Umfang (2026-12-17, Phase 3)
- **Wahl: Portionsrechner, Teigplaner (.ics), Suche + Tags, Kochmodus.** Nicht im MVP: Einkaufsliste, Favoriten

## D8 – Hosting (revidiert D2) (2026-12-17, Phase 4)
- User fragte nach Hosting beim Agent; Pro/Contra Werkbank-App vs. Homelab dargestellt
- **Wahl: Werkbank-App /app/rezepte/** (nur VLAN/VPN, BasicAuth); Umzug ins Homelab später möglich, da statisch

## D9 – Umfang Direktpush-Ausnahme (2026-12-17)
- **Wahl: nur Rezeptdateien (YAML + Bilder) direkt auf main**; App-Code weiter per PR mit Review an LetsDrinkSomeTea

## D10 – Format (2026-12-17, Phase 4)
- Optionen: Markdown + Frontmatter (Obsidian-kompatibel) / YAML
- Empfehlung: Markdown (User könnte selbst editieren)
- **Wahl: YAML** – User editiert nicht selbst (D11), nur über Agent + App

## D11 – Bearbeitung (2026-12-17)
- **Obsidian wird nicht weiter genutzt**; Pflege nur über Agent + App

## D12 – Versuche/Varianten (2026-12-17, Phase 3)
- **Wahl: nur aktuelle Version** (Historie in git); Ciabatta → Versuch 4 (8/10) übernehmen

## D13 – Ideen-Liste / Detailgrad (2026-12-17, Phase 1)
- User: Ideen.md ist Inspiration für einfache Gerichte, braucht dafür keine Rezepte. Er kocht gut, braucht keine detaillierte Anleitung.
- **Wichtig sind Mengen, Verhältnisse, Teig, Ruhe-/Gehzeiten, Temperaturen.** Schritte knapp halten.
- Annahme (zu bestätigen im Mockup): Ideen als schlichte Inspirationsliste ohne Rezepte in der App

## D14 – Mockup-Feedback C29 (2026-12-17, Phase 3)
- Keine #Tags in der Rezeptansicht anzeigen (Tags nur zum Filtern)
- Auch bei Brot/Teig skalieren (z. B. nach Mehlmenge oder Anzahl Brote)
- Design zu generisch → 3 mutige, verschiedene Design-Richtungen zeigen

## D15 – Inspiration (2026-12-17)
- **Wahl: kleine Inspirations-Seite** (Namen, Links klickbar, ggf. Zufallsvorschlag)

## D16 – Kochmodus (2026-12-17)
- **Wahl: nur Schalter „Bildschirm bleibt an“** (Wake Lock), kein Abhaken

## D17 – Design-Richtung (2026-12-17, Phase 3)
- C30 Gärzeit / C31 Waage / C32 Karteikasten: **alle abgelehnt – zu aufgeregt**
- User will: **Charme, aber nicht überladen, nicht 0815**. Ruhig, eine kleine Besonderheit statt vieler Effekte.
- Fotos: **nebensächlich**, oft keine vorhanden → Layout muss ohne Bild gut aussehen, Bild höchstens klein/optional

## D18 – Design (2026-12-17, Phase 3)
- Optionen C33: 1 Kladde / 2 Emaille / 3 Etikett
- Empfehlung: 1 Kladde
- **Wahl: 1 Kladde + Titel-Etikett aus 3.** −/+-Knöpfe müssen sauber zentriert sein (waren es nicht)

## D19 – Bildschirme C35 (2026-12-17, Phase 3)
- Alles passt, außer „Bildschirm bleibt an“ (Klärung offen)
- Versionsangabe kurz: **„v4“ statt „Versuch 4“**
- **Start-Rezepte: Waffeln, Kaiserschmarrn, Sarme, Ciabatta** (nicht alle 12 Beispiele)

## D20 – „Bildschirm bleibt an“ + Go (2026-12-17)
- Funktion bleibt, nur dezenter: **Augen-Symbol oben rechts** neben „‹ Rezepte“ statt Checkbox
- **Go**: ~/work/rezepte, Repo LetsDrinkSomeTea/Rezepte (privat, vom User angelegt), Werkbank-App /app/rezepte/ (:8095)
- Zeitplan-Vorschlag: heute 18 Uhr, sonst morgen 18 Uhr

## D21 – Hosting + Dunkelmodus (revidiert D8) (2026-12-17)
- Nicht als Werkbank-App, sondern eigene Seite. Optionen: VPS mit Passwort / GitHub Pages öffentlich
- Empfehlung: VPS (privat). **Wahl: GitHub Pages, öffentlich** (Action baut bei Push auf main)
- Dunkelmodus „nicht stimmig“ → **warmes Anthrazit** (Grund #201F1D, Schrift #ECE6DA, Randlinie #B9776A)

## D22 – Gehzeiten im Kalender, Zeiten im Rezept (2026-12-22)
- Kalender C40: A Gehzeiten als Block / B nur „Teig ist fertig“ / C einzeln ab jetzt. **Wahl: A** (aktive Schritte nicht mehr als Termin)
- Rezeptseite C40: 1 eine Liste mit Dauer + Uhrzeit / 2 Zubereitung und Zeitplan getrennt. **Wahl: 1**
- Zusätzlich gewünscht: Knopf **„Jetzt beginnen“** und **„ab hier“** je Schritt (Plan ab jetzt neu rechnen, frühere Schritte erledigt)

## D23 – Ballen beim Pizzateig (2026-12-30)
- Optionen C54: A Größe umschalten / B gezeichnete Ballen / C beide Teilungen als Zeilen; danach C55: D Gesamtgewicht + Ballenzahl per +/−
- Empfehlung: zuerst B, dann D. **Wahl: D** (Mehl in 250-g-Schritten, Ballenzahl frei, Ballengewicht ergibt sich)
