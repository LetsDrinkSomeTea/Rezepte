#!/usr/bin/env python3
"""Prüft rezepte/**/*.yaml und inspiration.yaml und baut dist/ (App + data.json).

Aufruf: ./build.py          → baut dist/
        ./build.py --check  → nur prüfen
"""
import json, shutil, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
KATEGORIEN = {"brot": "Brot", "teig": "Teige", "suess": "Süß", "herzhaft": "Herzhaft", "bar": "Bar"}  # Reihenfolge = Anzeige
fehler = []

def zutat(z, wo):
    if isinstance(z, dict) and set(z) == {"gruppe"}:
        return {"gruppe": str(z["gruppe"])}
    if not isinstance(z, list) or len(z) < 3:
        fehler.append(f"{wo}: Zutat muss [Menge, Einheit, Name, Notiz…] sein: {z!r}"); return None
    menge, einheit, name, *rest = z
    opts = rest.pop() if rest and isinstance(rest[-1], dict) else {}
    if menge is not None and not isinstance(menge, (int, float)):
        fehler.append(f"{wo}: Menge keine Zahl: {z!r}")
    return {"menge": menge, "einheit": einheit or "", "name": str(name), "notizen": [str(x) for x in rest],
            "mehl": bool(opts.get("mehl"))}

def schritt(s, wo):
    if isinstance(s, str):
        return {"text": s}
    if not isinstance(s, dict) or "text" not in s:
        fehler.append(f"{wo}: Schritt braucht text: {s!r}"); return None
    erlaubt = {"text", "kurz", "dauer", "spanne", "ruhe", "parallel"}
    if set(s) - erlaubt:
        fehler.append(f"{wo}: unbekannte Felder {set(s) - erlaubt}")
    if "dauer" in s and not isinstance(s["dauer"], (int, float)):
        fehler.append(f"{wo}: dauer in Minuten angeben")
    if "spanne" in s:
        sp = s["spanne"]
        if not (isinstance(sp, list) and len(sp) == 2 and all(isinstance(x, (int, float)) for x in sp)
                and isinstance(s.get("dauer"), (int, float)) and sp[0] < sp[1] and sp[0] <= s["dauer"] <= sp[1]):
            fehler.append(f"{wo}: spanne muss [von, bis] in Minuten sein und dauer enthalten")
    return {k: s[k] for k in erlaubt if k in s}

def zeit_text(m):
    if m < 60: return f"{m} Min."
    q = round(m / 15)           # Viertelstunden
    h, r = divmod(q, 4)
    return f"{h}{['', '¼', '½', '¾'][r]} Std."

def rezept(p):
    wo = str(p.relative_to(ROOT))
    d = yaml.safe_load(p.read_text())
    erlaubt = {"name", "untertitel", "menge", "teig", "ballen", "zeit", "zutaten", "schritte", "notiz", "hinweis", "quelle"}
    if set(d) - erlaubt: fehler.append(f"{wo}: unbekannte Felder {set(d) - erlaubt}")
    for k in ("name", "menge", "zutaten"):
        if k not in d: fehler.append(f"{wo}: Feld {k} fehlt"); return None
    m = d["menge"]
    if not isinstance(m, dict) or not isinstance(m.get("zahl"), (int, float)) or not m.get("einheit"):
        fehler.append(f"{wo}: menge braucht zahl und einheit"); return None
    zut = [x for i, z in enumerate(d["zutaten"]) if (x := zutat(z, f"{wo} Zutat {i+1}"))]
    sch = [x for i, s in enumerate(d.get("schritte") or []) if (x := schritt(s, f"{wo} Schritt {i+1}"))]
    teig = bool(d.get("teig"))
    mehl = sum(z["menge"] or 0 for z in zut if z.get("mehl"))
    if teig and not mehl: fehler.append(f"{wo}: teig: true, aber keine Zutat mit {{mehl: true}}")
    ballen = bool(d.get("ballen"))
    if ballen and not (teig and isinstance(m["zahl"], int) and m["zahl"] > 0):
        fehler.append(f"{wo}: ballen: true braucht teig: true und eine ganze Zahl in menge")
    if not ballen and any("{ballen}" in s["text"] + s.get("kurz", "") for s in sch):
        fehler.append(f"{wo}: {{ballen}} im Schritt nur mit ballen: true")
    # Teiggewicht: alle Gramm-Zutaten bis zur ersten Gruppe (danach z. B. Belag)
    ende = next((i for i, z in enumerate(zut) if "gruppe" in z), len(zut))
    gewicht = sum(z["menge"] or 0 for z in zut[:ende] if z["einheit"] == "g")
    plan = any(s.get("dauer") for s in sch) and teig
    if plan and not all(s.get("dauer") for s in sch):
        fehler.append(f"{wo}: Für den Zeitplan braucht jeder Schritt eine dauer")
    zeit = d.get("zeit") or sum(s.get("dauer", 0) for s in sch if not s.get("parallel"))
    ruhe = sum(s.get("dauer", 0) for s in sch if s.get("ruhe"))
    if not zeit: fehler.append(f"{wo}: zeit fehlt (Minuten) und lässt sich nicht aus den Schritten berechnen")
    kat = p.parent.name
    if kat not in KATEGORIEN: fehler.append(f"{wo}: unbekannte Kategorie {kat} (erlaubt: {', '.join(KATEGORIEN)})")
    return {"id": p.stem, "kategorie": KATEGORIEN.get(kat, kat), "name": d["name"], "untertitel": d.get("untertitel", ""),
            "menge": {"zahl": m["zahl"], "einheit": m["einheit"], "mehrzahl": m.get("mehrzahl", m["einheit"]),
                      "schritt": m.get("schritt", 1), "geschaetzt": bool(m.get("geschaetzt"))},
            "teig": teig, "mehlBasis": mehl, "ballen": ballen, "teigGewicht": gewicht, "plan": plan, "zeit": zeit, "zeitText": zeit_text(zeit), "ruheText": zeit_text(ruhe) if ruhe else "",
            "zutaten": zut, "schritte": sch, "notiz": d.get("notiz", ""), "hinweis": d.get("hinweis", ""), "quelle": d.get("quelle", "")}

def inspiration():
    p = ROOT / "inspiration.yaml"
    if not p.exists(): return []
    out = []
    for x in yaml.safe_load(p.read_text()) or []:
        name, _, link = str(x).partition("|")
        out.append({"name": name.strip(), **({"link": link.strip()} if link.strip() else {})})
    return out

def spickzettel(p):
    wo = str(p.relative_to(ROOT))
    d = yaml.safe_load(p.read_text())
    erlaubt = {"name", "untertitel", "spalten", "zeilen", "notiz", "quelle"}
    if set(d) - erlaubt: fehler.append(f"{wo}: unbekannte Felder {set(d) - erlaubt}")
    sp, ze = d.get("spalten"), d.get("zeilen")
    if not d.get("name") or not isinstance(sp, list) or not isinstance(ze, list) or not ze:
        fehler.append(f"{wo}: name, spalten und zeilen (Listen) nötig"); return None
    if any(isinstance(x, (dict, list)) for x in sp):
        fehler.append(f"{wo}: spalten nur Text (Doppelpunkt? in Anführungszeichen setzen)"); return None
    for i, z in enumerate(ze):
        if not isinstance(z, list) or len(z) != len(sp) or any(isinstance(x, (dict, list)) for x in z):
            fehler.append(f"{wo} Zeile {i+1}: braucht {len(sp)} Werte (Text) wie spalten"); return None
    return {"id": p.stem, "name": d["name"], "untertitel": d.get("untertitel", ""),
            "spalten": [str(x) for x in sp], "zeilen": [["" if x is None else str(x) for x in z] for z in ze],
            "notiz": d.get("notiz", ""), "quelle": d.get("quelle", "")}

def main():
    dateien = sorted((ROOT / "rezepte").glob("*/*.yaml"))
    rez = [r for p in dateien if (r := rezept(p))]
    spick = sorted((s for p in sorted((ROOT / "spickzettel").glob("*.yaml")) if (s := spickzettel(p))),
                   key=lambda s: s["name"].lower())
    ids = [r["id"] for r in rez]
    for i in {x for x in ids if ids.count(x) > 1}: fehler.append(f"Dateiname doppelt: {i}")
    if fehler:
        print("Fehler:\n  " + "\n  ".join(fehler)); sys.exit(1)
    rez.sort(key=lambda r: (list(KATEGORIEN.values()).index(r["kategorie"]), r["name"].lower()))
    data = {"kategorien": [k for k in KATEGORIEN.values() if any(r["kategorie"] == k for r in rez)],
            "rezepte": rez, "spickzettel": spick, "inspiration": inspiration()}
    print(f"ok: {len(rez)} Rezepte, {len(spick)} Spickzettel, {len(data['inspiration'])} Ideen")
    if "--check" in sys.argv: return
    dist = ROOT / "dist"
    tmp = ROOT / ".dist-neu"
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.copytree(ROOT / "app", tmp)
    (tmp / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    old = ROOT / ".dist-alt"
    shutil.rmtree(old, ignore_errors=True)
    if dist.exists(): dist.rename(old)
    tmp.rename(dist)
    shutil.rmtree(old, ignore_errors=True)

if __name__ == "__main__":
    main()
