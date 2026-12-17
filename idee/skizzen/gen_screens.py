#!/usr/bin/env python3
"""Alle Bildschirme im Stil Kladde (D18) als eine Card."""
import sys, pathlib
F = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
fonts = "\n".join((F / f"{n}.inline").read_text() for n in ["Newsreader", "Young+Serif", "Instrument+Sans"])
MINUS = '<svg viewBox="0 0 14 14"><path d="M2 7h10"/></svg>'
PLUS = '<svg viewBox="0 0 14 14"><path d="M2 7h10M7 2v10"/></svg>'
def scale(txt, id_=""):
    return f'<div class="scale"{id_}><button aria-label="weniger">{MINUS}</button><span>{txt}</span><button aria-label="mehr">{PLUS}</button></div>'
def label(t, sub):
    return f'<div class="label"><div><h3>{t}</h3><p class="sub">{sub}</p></div></div>'
def rows(z):
    out = []
    for a, n, *e in z:
        if a == "#":
            out.append(f'<tr class="grp"><td class="a"></td><td class="n">{n}</td></tr>'); continue
        out.append(f'<tr><td class="a">{a}</td><td class="n">{n}{" <em>"+e[0]+"</em>" if e else ""}</td></tr>')
    return '<div class="m"><table>' + "".join(out) + '</table></div>'
def steps(s):
    return '<div class="m"><ol class="st">' + "".join(f'<li class="{"r" if r else ""}"><span class="no">{i+1}</span><span>{t}</span></li>' for i, (t, r) in enumerate(s)) + '</ol></div>'
def nav(active):
    return f'<nav><a class="{"on" if active=="r" else ""}">Rezepte</a><a class="{"on" if active=="i" else ""}">Inspiration</a></nav>'
back = '<a class="back">‹ Rezepte</a>'
wake = '<label class="wake"><input type="checkbox"> Bildschirm bleibt an</label>'

S = {}
S["Übersicht"] = ("Liste nach Kategorien, Suche findet auch Zutaten. Statt Beschreibung die Zeit.", nav("r") + """
<input class="search" placeholder="Suchen, auch nach Zutaten" aria-label="Suchen">
<div class="cats"><a class="on">Alle</a><a>Brot</a><a>Süß</a><a>Herzhaft</a><a>Bar</a></div>
<p class="grp">Brot</p><ul class="list"><li><b>Ciabatta</b><small>3½ Std.</small></li></ul>
<p class="grp">Süß</p><ul class="list"><li><b>Fasnetsküchle</b><small>2 Std.</small></li><li><b>Kaiserschmarrn</b><small>45 Min.</small></li><li><b>Schwedische Mandeltorte</b><small>2 Std.</small></li><li><b>Waffeln</b><small>20 Min.</small></li></ul>
<p class="grp">Herzhaft</p><ul class="list"><li><b>Flatbread</b><small>20 Min.</small></li><li><b>Sarme</b><small>4 Std.</small></li></ul>
<p class="grp">Bar</p><ul class="list"><li><b>Blue Hawaiian</b><small>1 Glas</small></li><li><b>Mojito</b><small>1 Glas</small></li><li><b>…</b><small></small></li></ul>""")

S["Suche"] = ("Tippen filtert sofort. Treffer in Zutaten werden genannt.", nav("r") + """
<input class="search" value="Haferflocken" aria-label="Suchen">
<ul class="list hit"><li><b>Schwedische Mandeltorte</b><small>2 Std.</small></li></ul><p class="why">in den Zutaten: 200 g Haferflocken</p>
<p class="empty">Sonst nichts gefunden. Schick mir ein Rezept mit Haferflocken, dann trage ich es ein.</p>""")

S["Rezept"] = ("Normales Rezept: Portionen ändern, Schritte knapp, Wartezeit kursiv. Geschätzte Werte sind gekennzeichnet.", back + label("Kaiserschmarrn", "Pfanne, 45 Min.") + scale("4 Portionen <i class='est'>geschätzt</i>") + rows([
 ("6", "Eier"), ("1 Pck.", "Vanillezucker"), ("250 g", "Mehl"), ("500 ml", "Milch"), ("50 g", "Butter"), ("1 EL", "Zucker", "plus 2 TL zum Karamellisieren"), ("", "Salz, Puderzucker")]) +
 '<p class="k">Zubereitung</p>' + steps([("Eier trennen. Eigelb mit Vanillezucker, Salz und Zucker schaumig schlagen.", 0), ("Mehl und Milch abwechselnd einrühren, zerlassene Butter dazu.", 0), ("30 Min. ruhen lassen, dann nochmals durchschlagen.", 1), ("Eischnee unterheben, 1 cm hoch in die Pfanne, vierteln, wenden, zerteilen, karamellisieren.", 0)]) + wake)

S["Teig"] = ("Teigrezept: Rechnen nach Broten bzw. Mehl, Bäckerprozente, Zeitplan rückwärts mit Kalender-Knopf.", back + label("Ciabatta", "80 % Wasser, v4") + '<div id="cia"></div>' + wake)

S["Torte"] = ("Zutaten in Gruppen, skaliert über die Formgröße. Hinweis, wenn im Original etwas widersprüchlich ist.", back + label("Schwedische Mandeltorte", "ohne Nüsse, 2 Std. + 30 Min. kühlen") + scale("Springform Ø 26 cm") +
 '<p class="hint">Das Original nennt in der Zubereitung 250 g Haferflocken und 200 g Butter. Ich habe die Zutatenliste übernommen. Was stimmt?</p>' + rows([
 ("#", "Böden"), ("8", "Eiweiß"), ("2 Prisen", "Salz"), ("150 g", "Zucker"), ("200 g", "Haferflocken", "fein gemahlen"), ("50 g", "Mehl"),
 ("#", "Vanillecreme"), ("250 ml", "Sahne"), ("1", "Vanilleschote"), ("8", "Eigelb"), ("100 g", "Zucker"), ("100 g", "Butter", "weich"), ("100 g", "Frischkäse"),
 ("#", "Deko"), ("50 g", "Kokosraspel")]) + '<p class="k">Zubereitung</p>' + steps([("Je 4 Eiweiß mit Salz und 75 g Zucker steif schlagen, Hälfte der Haferflocken unterheben, 15 Min. bei 180 °C backen. Zweimal.", 0), ("Sahne erhitzen, Eigelb mit 50 g Zucker und Vanillemark aufschlagen, zusammen andicken.", 0), ("Auf Zimmertemperatur abkühlen lassen.", 1), ("Butter mit 50 g Zucker schaumig, Creme löffelweise einrühren. Beide gleich warm!", 0), ("Schichten, mit Kokos bestreuen, mind. 30 Min. kalt stellen.", 1)]))

S["Cocktail"] = ("Cocktails rechnen nach Gläsern, Mengen in cl.", back + label("Mojito", "Longdrinkglas") + scale("1 Glas") + rows([
 ("5 cl", "weißer Rum"), ("1", "Limette", "geachtelt"), ("2 TL", "brauner Zucker"), ("8 Blatt", "Minze"), ("", "Crushed Ice"), ("6 cl", "Soda", "zum Auffüllen")]) +
 '<p class="k">Zubereitung</p>' + steps([("Limette, Zucker und Minze im Glas leicht andrücken.", 0), ("Mit Crushed Ice füllen, Rum dazu, mit Soda auffüllen.", 0)]))

S["Inspiration"] = ("Deine Ideen-Liste: einfache Gerichte ohne Rezept. Ein Vorschlag oben, darunter alle.", nav("i") + """
<p class="k">Heute vielleicht</p><p class="pick">Geschmorter Spitzkohl</p><button class="ghost">Andere Idee</button>
<ul class="ideas"><li>Pfannkuchen</li><li>Nudeln mit Feta</li><li>Rösti</li><li>Reis mit Pilz-Hähnchen-Geschnetzeltem</li><li>Wraps</li><li>Tortellini in Käse-Sahne-Soße</li><li>Nudeln mit Rahmspinat</li><li>Käsespätzle</li><li><a>One-Pot-Pasta Spitzkohl</a> <em>rewe.de</em></li><li>Lasagne</li><li>Kartoffelgratin</li><li>Maultaschen</li><li>Flammkuchen</li><li>Gebackene Ravioli</li><li>…</li></ul>""")

S["Dunkel"] = ("Dunkelmodus folgt dem Handy. Gleiche Randlinie, gedämpfte Farben.", back + label("Ciabatta", "80 % Wasser, v4") + '<div id="cia2"></div>')

phones = "".join(f'<div class="col"><h2>{k}</h2><p>{d}</p><div class="ph{" dark" if k=="Dunkel" else ""}">{b}</div></div>' for k, (d, b) in S.items())

HTML = f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
{fonts}
*{{box-sizing:border-box}}
body{{margin:0;background:#f2f3f1;color:#222;font:15px/1.5 'Instrument Sans',sans-serif;padding:18px}}
.head{{max-width:66ch;margin-bottom:16px}}.head h1{{font:600 22px/1.2 'Instrument Sans';margin:0 0 4px}}.head p{{margin:0;color:#555}}
.cols{{display:flex;gap:18px;flex-wrap:wrap;align-items:flex-start}}
.col{{width:330px;max-width:100%}}.col>h2{{font:600 16px 'Instrument Sans';margin:0 0 2px}}.col>p{{margin:0 0 10px;color:#666;font-size:13.5px;min-height:3.2em}}
.ph{{--ink:#22392F;--mute:#7C8A83;--rule:#E6EAE7;--red:#E3A79B;--bg:#fff;--soft:#F3F6F4;
 background:var(--bg);color:var(--ink);border-radius:22px;padding:20px 20px 24px;box-shadow:0 0 0 1px #dcdedb;font:16.5px/1.55 'Newsreader',serif}}
.ph.dark{{--ink:#DCE6E0;--mute:#8E9C95;--rule:#2F3A35;--red:#9C5A50;--bg:#18201C;--soft:#222C27;box-shadow:none}}
nav{{display:flex;gap:18px;margin-bottom:14px}}nav a{{color:var(--mute);font-size:17px}}nav a.on{{color:var(--ink);border-bottom:1.5px solid var(--red)}}
.back{{display:block;color:var(--mute);font-style:italic;margin-bottom:10px}}
.search{{width:100%;font:italic 17px 'Newsreader';color:var(--ink);background:none;border:none;border-bottom:1.5px solid var(--ink);padding:6px 0;outline:none}}
.search::placeholder{{color:var(--mute)}}
.cats{{display:flex;gap:14px;margin:10px 0 6px;flex-wrap:wrap}}.cats a{{color:var(--mute)}}.cats a.on{{color:var(--ink);border-bottom:1.5px solid var(--red)}}
p.grp{{font-style:italic;color:var(--mute);margin:14px 0 0;font-size:15px}}
.list{{margin:0;padding:0;list-style:none}}.list li{{display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:6px 0;border-bottom:1px solid var(--rule)}}
.list b{{font-weight:400;font-size:19px}}.list small{{color:var(--mute);font-style:italic;font-size:14.5px;white-space:nowrap}}
.hit{{margin-top:12px}}.why{{color:var(--mute);font-style:italic;font-size:14.5px;margin:4px 0 0}}
.empty{{margin-top:26px;color:var(--mute)}}
.label{{text-align:center;border:1.5px solid var(--ink);border-radius:14px;padding:4px;margin:0 6px 4px}}
.label div{{border:1px solid var(--ink);border-radius:10px;padding:12px 8px 10px}}
.label h3{{font:400 30px/1.1 'Young Serif';margin:0}}.label .sub{{font-style:italic;color:var(--mute);margin:2px 0 0;font-size:15px}}
.scale{{display:flex;align-items:center;justify-content:center;gap:8px;margin:12px 0 14px;font-style:italic}}
.scale button{{width:32px;height:32px;border-radius:50%;padding:0;display:grid;place-items:center;cursor:pointer;flex:none;border:1px solid var(--ink);background:none;color:var(--ink)}}
.scale svg{{width:14px;height:14px;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}}
.est{{color:var(--mute);font-size:14px}}
.m{{position:relative}}.m:before{{content:"";position:absolute;left:84px;top:0;bottom:0;width:1px;background:var(--red)}}
table{{width:100%;border-collapse:collapse}}td{{padding:3px 0;vertical-align:baseline}}
td.a{{width:84px;padding-right:12px;text-align:right;font-variant-numeric:lining-nums tabular-nums;font-weight:600;white-space:nowrap}}
td.n{{padding-left:12px}}td.n em{{color:var(--mute);font-size:14px}}
tr.grp td.n{{font-style:italic;color:var(--mute);padding-top:12px;font-size:15px}}
.k{{font-style:italic;color:var(--mute);margin:20px 0 6px;font-size:15px}}
ol.st{{list-style:none;margin:0;padding:0}}ol.st li{{display:grid;grid-template-columns:84px 1fr;padding:3px 0}}
ol.st .no{{text-align:right;padding-right:12px;color:var(--mute);font-variant-numeric:lining-nums}}ol.st li>span+span{{padding-left:12px}}ol.st li.r>span+span{{font-style:italic;color:var(--mute)}}
.plan ol{{list-style:none;padding:0;margin:8px 0 0}}.plan li{{display:grid;grid-template-columns:84px 1fr}}
.plan time{{text-align:right;padding-right:12px;font-variant-numeric:lining-nums tabular-nums}}.plan li span{{padding-left:12px}}.plan li.r span{{font-style:italic;color:var(--mute)}}
.plan input{{font:15px 'Newsreader';padding:4px 6px;border-radius:6px;border:1px solid var(--rule);color:var(--ink);background:var(--bg);color-scheme:light dark}}
.cal,.ghost{{margin-top:14px;font:600 16px 'Newsreader';padding:9px 14px;border-radius:10px;cursor:pointer;background:var(--ink);color:var(--bg);border:none}}
.ghost{{background:none;color:var(--ink);border:1px solid var(--ink);margin:0 0 14px}}
.wake{{display:flex;gap:8px;align-items:center;margin-top:20px;color:var(--mute);font-style:italic}}.wake input{{accent-color:#22392F;width:18px;height:18px}}
.hint{{background:var(--soft);border-left:2px solid var(--red);padding:8px 10px;font-size:15px;margin:0 0 10px}}
.pick{{font:400 28px/1.2 'Young Serif';margin:0 0 10px}}
.ideas{{columns:1;padding:0;margin:8px 0 0;list-style:none;border-top:1px solid var(--rule)}}.ideas li{{padding:4px 0;border-bottom:1px solid var(--rule)}}.ideas a{{text-decoration:underline;text-decoration-color:var(--red)}}.ideas em{{color:var(--mute);font-size:14px}}
</style></head><body>
<div class="head"><h1>Rezepte: alle Bildschirme im Stil Kladde</h1><p>Mit deinen Rezepten. Bei Ciabatta funktionieren Rechner und Zeitplan, die übrigen Bildschirme sind statisch.</p></div>
<div class="cols">{phones}</div>
<script>
const Z=[[290,'g','Mehl 550'],[210,'g','Mehl 1050'],[400,'g','Wasser'],[21,'g','Frischhefe'],[1,'TL','Zucker, gehäuft'],[0.67,'TL','Salz'],[4,'EL','Rapsöl'],[1,'TL','Oregano, gehäuft']];
const S=[['Kneten',10],['Gehen lassen',90,1],['Salz, Öl, Oregano einkneten',10],['Gehen lassen',60,1],['Falten und formen',5],['Gehen lassen',30,1],['Backen, 220 °C',25]];
const FR={{0.25:'¼',0.33:'⅓',0.5:'½',0.67:'⅔',0.75:'¾'}};
function frac(v){{let i=Math.floor(v),f=v-i;const c=[0,.25,.33,.5,.67,.75,1];let r=c.reduce((a,b)=>Math.abs(b-f)<Math.abs(a-f)?b:a);if(r==1){{i++;r=0}}return r?(i||'')+FR[r]:String(i)}}
const amt=(v,u)=>u=='g'?(v>=100?Math.round(v/5)*5:Math.round(v)).toLocaleString('de-DE')+' g':frac(v)+' '+u;
const hm=d=>d.toLocaleTimeString('de-DE',{{hour:'2-digit',minute:'2-digit'}});
const dur=m=>m>=60?(m/60).toLocaleString('de-DE')+' Std.':m+' Min.';
const M='{MINUS}',P='{PLUS}';
function render(el,b,tg){{
 const rows=Z.map(([x,u,n])=>({{a:amt(x*b/2,u),n,e:[u=='g'?Math.round(x/5)+' %':'',n=='Frischhefe'?frac(x*b/2/42)+' Würfel':''].filter(Boolean).join(', ')}}));
 let t=new Date(tg).getTime();const p=[];for(let i=S.length-1;i>=0;i--){{t-=S[i][1]*60000;p.unshift([new Date(t),...S[i]])}}
 p.splice(p.length-1,0,[new Date(p[p.length-1][0]-30*60000),'Ofen vorheizen',30,0]);
 const qty=(b/2==1?'1 Brot':(b/2).toLocaleString('de-DE')+' Brote')+' ('+(b*250).toLocaleString('de-DE')+' g Mehl)';
 el.innerHTML=`<div class="scale"><button data-d="-1" aria-label="weniger">${{M}}</button><span>${{qty}}</span><button data-d="1" aria-label="mehr">${{P}}</button></div>
 <div class="m"><table>${{rows.map(r=>`<tr><td class="a">${{r.a}}</td><td class="n">${{r.n}}${{r.e?` <em>${{r.e}}</em>`:''}}</td></tr>`).join('')}}</table></div>
 <div class="plan"><p class="k">Zeitplan, fertig am</p><input type="datetime-local" value="${{tg}}" aria-label="fertig am"><div class="m"><ol>${{p.map(([d,s,m,r])=>`<li class="${{r?'r':''}}"><time>${{hm(d)}}</time><span>${{s}}, ${{dur(m)}}</span></li>`).join('')}}<li><time>${{hm(new Date(tg))}}</time><span>fertig</span></li></ol></div><button class="cal">In den Kalender</button></div>`;
 el.querySelectorAll('.scale button').forEach(x=>x.onclick=()=>render(el,Math.max(1,b+ +x.dataset.d),tg));
 el.querySelector('input').onchange=e=>render(el,b,e.target.value||tg);
}}
render(document.getElementById('cia'),2,'2026-12-19T19:00');render(document.getElementById('cia2'),2,'2026-12-19T19:00');
</script></body></html>"""
(OUT / "screens-kladde.html").write_text(HTML); print("ok")
