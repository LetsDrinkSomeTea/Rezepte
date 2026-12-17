#!/usr/bin/env python3
"""Erzeugt 3 Design-Entwürfe (HTML, alles inline) für die Rezepte-App."""
import sys, pathlib
FONTS = pathlib.Path(sys.argv[1])   # Ordner mit *.inline (base64 @font-face)
OUT = pathlib.Path(sys.argv[2])
f = lambda n: (FONTS / f"{n}.inline").read_text()

CORE = r"""
const CIA={basisMehl:500,zut:[[290,'g','Mehl 550',1],[210,'g','Mehl 1050',1],[400,'g','Wasser'],[21,'g','Frischhefe'],[1,'TL','Zucker, gehäuft'],[0.67,'TL','Salz'],[4,'EL','Rapsöl'],[1,'TL','Oregano, gehäuft']],
 schritte:[['Kneten: Mehl, Wasser, Zucker, Hefe',10,'w'],['Erste Gare',90,'r'],['Salz, Öl, Oregano einkneten',10,'w'],['Zweite Gare',60,'r'],['Falten und formen',5,'w'],['Stückgare',30,'r'],['Backen bei 220 °C',25,'b']]};
let mehl=500;
const FR={0.25:'¼',0.5:'½',0.75:'¾',0.33:'⅓',0.67:'⅔'};
function frac(v){let i=Math.floor(v),f=v-i;const c=[0,.25,.33,.5,.67,.75,1];let r=c.reduce((a,b)=>Math.abs(b-f)<Math.abs(a-f)?b:a);if(r==1){i++;r=0}if(!r)return String(i);return (i?i:'')+FR[r]}
function amt(v,u){if(u=='g'){const r=v>=100?Math.round(v/5)*5:Math.round(v);return [r.toLocaleString('de-DE'),'g']}return [frac(v),u]}
function rows(){const k=mehl/CIA.basisMehl;return CIA.zut.map(([v,u,n,fl])=>{const [a,e]=amt(v*k,u);return {a,e,n,p:u=='g'?Math.round(v/CIA.basisMehl*100):null,extra:n=='Frischhefe'?frac(v*k/42)+' Würfel':''}})}
function brote(){return Math.max(1,Math.round(mehl/500*2)/2)}
function plan(target){let t=target.getTime();const out=[];for(let i=CIA.schritte.length-1;i>=0;i--){const [s,m,k]=CIA.schritte[i];t-=m*60000;out.unshift({s,m,k,t:new Date(t)})}
 const bake=out[out.length-1];out.splice(out.length-1,0,{s:'Ofen auf 220 °C vorheizen',m:30,k:'p',t:new Date(bake.t-30*60000)});return out}
const hm=d=>d.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit'});
const wd=d=>d.toLocaleDateString('de-DE',{weekday:'short'});
const dur=m=>m>=60?(m/60).toLocaleString('de-DE')+' h':m+' min';
"""

LIST = [("Ciabatta","Brot","500 g Mehl, 80 % Wasser","3½ h"),("Fasnetsküchle","Süß","Hefeteig, 500 g Mehl","2 h"),
        ("Kaiserschmarrn","Süß","6 Eier, 250 g Mehl","45 min"),("Waffeln","Süß","250 g Mehl, ¼ l Milch","20 min"),
        ("Schwedische Mandeltorte","Süß","8 Eier, Haferflockenboden","2 h"),("Sarme","Herzhaft","1 kg Hack, 125 g Graupen","4 h"),
        ("Flatbread","Herzhaft","170 g Mehl, 150 g Joghurt","20 min"),("Mojito","Cocktails","5 cl Rum","3 min")]

# ---------------------------------------------------------------- A: Gärzeit
A = """<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
%FONTS%
:root{--flour:#E9EEF4;--ink:#172443;--yeast:#F2B705;--crust:#9A4E1C;--line:#C9D3E0;--soft:#5A6782}
*{box-sizing:border-box}body{margin:0;background:var(--flour);color:var(--ink);font:16px/1.45 'IBM Plex Sans Condensed',sans-serif;padding:20px}
.intro{max-width:70ch;margin:0 0 18px}.intro h1{font:900 44px/1 'Big Shoulders Display';margin:0 0 6px;letter-spacing:.01em}.intro p{margin:0;color:var(--soft)}
.screens{display:flex;gap:22px;flex-wrap:wrap;align-items:flex-start}
.ph{width:380px;max-width:100%;background:#fff;border-radius:26px;padding:20px 18px;box-shadow:0 0 0 2px var(--ink)}
.ph h2{font:900 40px/.95 'Big Shoulders Display';margin:4px 0 14px;text-transform:none}
.cats{display:flex;gap:4px;margin-bottom:12px;flex-wrap:wrap}.cats button{font:600 14px 'IBM Plex Sans Condensed';border:2px solid var(--ink);background:none;color:var(--ink);border-radius:20px;padding:3px 12px}
.cats button.on{background:var(--ink);color:#fff}
.r{display:grid;grid-template-columns:62px 1fr;gap:12px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.r b{font:800 24px/1 'Big Shoulders Display';display:block}.r span{color:var(--soft);font-size:14px}
.mini{width:62px;height:62px}
.dial{display:block;margin:0 auto;width:300px;max-width:100%}
.dial text{font-family:'Big Shoulders Display'}
.when{display:flex;gap:8px;align-items:center;justify-content:center;margin:6px 0 4px;font-weight:600}
.when input{font:600 15px 'IBM Plex Sans Condensed';border:2px solid var(--ink);border-radius:10px;padding:5px 8px;color:var(--ink);background:#fff}
ol.tl{list-style:none;padding:0;margin:10px 0 0}ol.tl li{display:grid;grid-template-columns:52px 10px 1fr;gap:10px;align-items:baseline;padding:4px 0}
ol.tl time{font:800 20px 'Big Shoulders Display';text-align:right}ol.tl i{width:10px;height:10px;border-radius:50%;display:inline-block}
ol.tl small{color:var(--soft)}
.k-w{background:var(--ink)}.k-r{background:var(--yeast)}.k-b{background:var(--crust)}.k-p{background:#fff;border:2px solid var(--crust)}
.scale{display:flex;align-items:center;gap:10px;margin:18px 0 6px;font-weight:600}.scale input{flex:1;accent-color:var(--ink)}
.scale output{font:900 26px 'Big Shoulders Display';min-width:84px;text-align:right}
table{width:100%;border-collapse:collapse}td{padding:5px 0;border-top:1px solid var(--line)}td.a{font:800 22px 'Big Shoulders Display';text-align:right;padding-right:12px;width:92px;white-space:nowrap}
td.p{color:var(--soft);text-align:right;font-size:14px;width:44px}
.btn{display:block;width:100%;margin-top:14px;padding:12px;border-radius:14px;border:none;background:var(--ink);color:#fff;font:700 16px 'IBM Plex Sans Condensed'}
.why{flex:1;min-width:260px;max-width:60ch}.why h3{font:900 26px 'Big Shoulders Display';margin:0 0 6px}.why li{margin:5px 0}
</style></head><body>
<div class="intro"><h1>A · Gärzeit</h1><p>Die Zeit ist das Hauptelement. Jedes Rezept hat einen Zeitring: Arbeitsschritte in Tintenblau, Gare in Hefegelb, Ofen in Krustenbraun. Schrift: schmale Display-Schrift wie auf einem Küchentimer.</p></div>
<div class="screens">
<div class="ph"><h2>Rezepte</h2><div class="cats"><button class="on">Alle</button><button>Brot</button><button>Süß</button><button>Herzhaft</button><button>Cocktails</button></div><div id="list"></div></div>
<div class="ph"><h2>Ciabatta</h2>
<svg class="dial" viewBox="0 0 300 300" id="dial"></svg>
<div class="when">fertig am <input type="datetime-local" id="tg" value="2026-12-19T19:00"></div>
<ol class="tl" id="tl"></ol>
<button class="btn">In den Kalender übernehmen</button>
<div class="scale"><span>Mehl</span><input type="range" min="250" max="1500" step="50" value="500" id="sl"><output id="mo"></output></div>
<div style="color:var(--soft);font-size:14px;margin-bottom:6px" id="br"></div>
<table id="zt"></table>
</div>
<div class="why"><h3>Was hier mutig ist</h3><ul>
<li>Der <b>Zeitring</b> ersetzt das Foto oben. Man sieht sofort, wie viel davon Warten ist.</li>
<li>Die Liste zeigt bei jedem Rezept einen <b>Mini-Ring</b> mit der Gesamtzeit statt eines Bildes.</li>
<li>Skaliert wird bei Brot über den <b>Mehl-Regler</b>, alle Mengen ziehen mit. Bäckerprozente stehen klein rechts.</li>
<li>Nachteil: Ohne Ruhezeiten (Cocktails, Waffeln) wirkt der Ring leer. Dort steht dann nur die Uhrzeit.</li></ul></div>
</div>
<script>%CORE%
const L=%LIST%;
const C={w:'#172443',r:'#F2B705',b:'#9A4E1C'};
function arc(cx,cy,r,a0,a1){const p=a=>[cx+r*Math.sin(a),cy-r*Math.cos(a)];const [x0,y0]=p(a0),[x1,y1]=p(a1);return `M${x0} ${y0}A${r} ${r} 0 ${a1-a0>Math.PI?1:0} 1 ${x1} ${y1}`}
function ring(steps,cx,cy,r,w,gap){const tot=steps.reduce((s,x)=>s+x.m,0);let a=0,o='';steps.forEach(x=>{const d=x.m/tot*2*Math.PI;o+=`<path d="${arc(cx,cy,r,a+gap,a+d-gap)}" stroke="${C[x.k]}" stroke-width="${w}" fill="none" stroke-linecap="butt"/>`;a+=d});return o}
document.getElementById('list').innerHTML=L.map(([n,c,d,t],i)=>{const mins={'3½ h':210,'2 h':120,'45 min':45,'20 min':20,'4 h':240,'3 min':3}[t];const s=i==0?CIA.schritte.map(([a,m,k])=>({m,k})):[{m:mins*.3,k:'w'},{m:mins*.5,k:i==1||i==2?'r':'w'},{m:mins*.2,k:'b'}];
 return `<div class="r"><svg class="mini" viewBox="0 0 62 62">${ring(s,31,31,24,9,.04)}<text x="31" y="36" text-anchor="middle" font-family="Big Shoulders Display" font-weight="800" font-size="15" fill="#172443">${t.replace(' min','′').replace(' h','h')}</text></svg><div><b>${n}</b><span>${d}</span></div></div>`}).join('');
function draw(){const p=plan(new Date(document.getElementById('tg').value||'2026-12-19T19:00'));const main=p.filter(x=>x.k!='p');
 const fin=new Date(main[main.length-1].t.getTime()+main[main.length-1].m*60000);
 document.getElementById('dial').innerHTML=ring(main,150,150,120,34,.012)+`<text x="150" y="128" text-anchor="middle" font-size="22" font-weight="500" fill="#5A6782">Start ${wd(main[0].t)} ${hm(main[0].t)}</text><text x="150" y="182" text-anchor="middle" font-size="64" font-weight="900" fill="#172443">${hm(fin)}</text><text x="150" y="208" text-anchor="middle" font-size="20" font-weight="500" fill="#5A6782">fertig</text>`;
 document.getElementById('tl').innerHTML=p.map(x=>`<li><time>${hm(x.t)}</time><i class="k-${x.k}"></i><span>${x.s} <small>${dur(x.m)}</small></span></li>`).join('')}
function zt(){mehl=+document.getElementById('sl').value;document.getElementById('mo').textContent=mehl.toLocaleString('de-DE')+' g';document.getElementById('br').textContent='reicht für '+brote().toLocaleString('de-DE')+' Brot'+(brote()==1?'':'e');
 document.getElementById('zt').innerHTML=rows().map(r=>`<tr><td class="a">${r.a} ${r.e}</td><td>${r.n}${r.extra?' <small style="color:#5A6782">('+r.extra+')</small>':''}</td><td class="p">${r.p!=null?r.p+' %':''}</td></tr>`).join('')}
document.getElementById('tg').oninput=draw;document.getElementById('sl').oninput=zt;draw();zt();
</script></body></html>"""

# ---------------------------------------------------------------- B: Waage
B = """<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
%FONTS%
:root{--paper:#FFFFFF;--cobalt:#1F3FD1;--black:#000;--signal:#FF4A1C;--grey:#8C8C8C;--mist:#EEF1FB}
*{box-sizing:border-box}body{margin:0;background:var(--mist);color:var(--black);font:16px/1.4 'Bricolage Grotesque',sans-serif;padding:20px;font-variation-settings:'opsz' 14}
.intro{max-width:70ch;margin:0 0 18px}.intro h1{font-size:46px;line-height:1;margin:0 0 8px;font-weight:800;font-variation-settings:'opsz' 96;letter-spacing:-.02em}.intro p{margin:0;color:#333}
.screens{display:flex;gap:22px;flex-wrap:wrap;align-items:flex-start}
.ph{width:380px;max-width:100%;background:var(--paper);border-radius:4px;overflow:hidden}
.ph .in{padding:18px}
.big{display:block;font-weight:800;font-variation-settings:'opsz' 96;letter-spacing:-.03em;line-height:.9}
.list a{display:block;text-decoration:none;color:var(--black);padding:12px 18px;border-top:2px solid var(--black)}
.list a b{font-size:30px}.list a span{display:flex;justify-content:space-between;color:var(--grey);font-size:14px;margin-top:4px}
.list a.cat{background:var(--cobalt);color:#fff;border:none;font-weight:700;padding:6px 18px;font-size:14px}
.top{background:var(--cobalt);color:#fff;padding:18px 18px 22px}
.top h2{margin:0;font-size:52px}
.dial{margin-top:16px}
.dial label{display:block;font-size:14px;opacity:.85}
.dial .val{font-size:96px;font-weight:800;font-variation-settings:'opsz' 96;letter-spacing:-.04em;line-height:.9;font-variant-numeric:tabular-nums}
.dial .val small{font-size:36px;letter-spacing:0}
.dial input{width:100%;accent-color:var(--signal);margin-top:6px}
.dial .bro{display:flex;gap:6px;margin-top:10px}.dial .bro button{flex:1;padding:8px 0;border:2px solid #fff;background:none;color:#fff;font:700 15px 'Bricolage Grotesque';border-radius:3px}
.dial .bro button.on{background:#fff;color:var(--cobalt)}
.z{display:grid;grid-template-columns:auto 1fr;column-gap:14px;align-items:baseline;padding:10px 18px 4px}
.z .a{font-size:40px;font-weight:800;font-variation-settings:'opsz' 96;letter-spacing:-.03em;text-align:right;font-variant-numeric:tabular-nums;line-height:1.05}
.z .a small{font-size:18px;font-weight:600;letter-spacing:0;margin-left:2px}
.z .n{font-size:16px}.z .n em{font-style:normal;color:var(--grey);font-size:13px;display:block}
.plan{background:var(--black);color:#fff;padding:18px}
.plan h3{margin:0 0 10px;font-size:24px;font-weight:800}
.plan input{font:600 15px 'Bricolage Grotesque';padding:6px 8px;border:none;border-radius:3px}
.plan ol{list-style:none;padding:0;margin:14px 0 0}.plan li{display:grid;grid-template-columns:70px 1fr;padding:6px 0;border-top:1px solid #333}
.plan li b{font-size:22px;font-variant-numeric:tabular-nums}.plan li.r b{color:var(--signal)}.plan li span small{color:#999;display:block;font-size:13px}
.plan button{margin-top:14px;width:100%;padding:12px;border:none;background:var(--signal);color:#000;font:800 17px 'Bricolage Grotesque';border-radius:3px}
.why{flex:1;min-width:260px;max-width:60ch}.why h3{font-size:26px;font-weight:800;margin:0 0 6px}.why li{margin:5px 0}
</style></head><body>
<div class="intro"><h1>B · Waage</h1><p>Die Zahlen sind das Design, wie das Display einer Küchenwaage. Mengen in riesigen Ziffern, der Rechner ist ein großer Regler ganz oben. Kobaltblau, Schwarz und ein Signalrot für Wartezeiten.</p></div>
<div class="screens">
<div class="ph list" id="list"></div>
<div class="ph">
<div class="top"><h2 class="big">Ciabatta</h2>
<div class="dial"><label for="sl">Mehl gesamt</label><div class="val" id="mo"></div><input type="range" min="250" max="1500" step="50" value="500" id="sl">
<div class="bro" id="bro"></div></div></div>
<div id="zt"></div>
<div class="plan"><h3>Fertig um</h3><input type="datetime-local" id="tg" value="2026-12-19T19:00"><ol id="tl"></ol><button>In den Kalender</button></div>
</div>
<div class="why"><h3>Was hier mutig ist</h3><ul>
<li>Oben steht die <b>Mehlmenge als Riesenzahl</b>. Schieben oder 1, 2 oder 3 Brote tippen, und alles darunter rechnet mit.</li>
<li>Mengen in 40-px-Ziffern, gut lesbar von der Arbeitsfläche aus. Text tritt zurück, du brauchst ihn kaum.</li>
<li>Die Liste ist reine Typografie ohne Bilder, nach Kategorie in blauen Bändern gruppiert.</li>
<li>Wartezeiten im Plan sind <b>rot</b>: Da musst du nichts tun, aber an der Uhrzeit hängt alles.</li>
<li>Nachteil: Fotos hätten hier kaum Platz. Das Bild würde klein im Kopf stehen oder ganz entfallen.</li></ul></div>
</div>
<script>%CORE%
const L=%LIST%;let last='';
document.getElementById('list').innerHTML=L.map(([n,c,d,t])=>{let h='';if(c!=last){h=`<a class="cat">${c}</a>`;last=c}return h+`<a><b class="big">${n}</b><span><span>${d}</span><span>${t}</span></span></a>`}).join('');
function zt(){mehl=+document.getElementById('sl').value;document.getElementById('mo').innerHTML=mehl.toLocaleString('de-DE')+'<small> g</small>';
 document.getElementById('bro').innerHTML=[1,2,3].map(b=>`<button class="${brote()==b?'on':''}" onclick="document.getElementById('sl').value=${b*500};zt()">${b} Brot${b>1?'e':''}</button>`).join('');
 document.getElementById('zt').innerHTML='<div class="z">'+rows().map(r=>`<div class="a">${r.a}<small>${r.e}</small></div><div class="n">${r.n}${r.p!=null||r.extra?`<em>${[r.p!=null?r.p+' % vom Mehl':'',r.extra].filter(Boolean).join(', ')}</em>`:''}</div>`).join('')+'</div>'}
function draw(){const p=plan(new Date(document.getElementById('tg').value||'2026-12-19T19:00'));document.getElementById('tl').innerHTML=p.map(x=>`<li class="${x.k=='r'?'r':''}"><b>${hm(x.t)}</b><span>${x.s}<small>${dur(x.m)}${x.k=='p'?', parallel':''}</small></span></li>`).join('')}
document.getElementById('sl').oninput=zt;document.getElementById('tg').oninput=draw;zt();draw();
</script></body></html>"""

# ---------------------------------------------------------------- C: Kartei
C = """<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
%FONTS%
:root{--pink:#FF48B0;--blue:#0078BF;--yellow:#FFE800;--green:#00A95C;--paper:#FCFCFA;--ink:#1d1d4f}
*{box-sizing:border-box}body{margin:0;background:var(--yellow);color:var(--ink);font:17px/1.45 'Zilla Slab',serif;padding:20px}
.intro{max-width:70ch;margin:0 0 20px}.intro h1{font:700 44px/1 'Zilla Slab';margin:0 0 8px}.intro p{margin:0}
.hand{font-family:'Caveat',cursive;font-weight:500}
.screens{display:flex;gap:26px;flex-wrap:wrap;align-items:flex-start}
.box{width:380px;max-width:100%}
.tabs{display:flex;gap:4px;padding-left:10px}.tabs span{padding:6px 14px 10px;border-radius:10px 10px 0 0;font-weight:700;font-size:15px;color:#fff;margin-bottom:-6px}
.card{background:var(--paper);border-radius:6px;padding:16px 18px;position:relative;box-shadow:6px 6px 0 var(--c,var(--blue));margin-bottom:14px;border:2px solid var(--ink)}
.card h2{font:700 30px/1.05 'Zilla Slab';margin:0}
.card .d{display:flex;justify-content:space-between;align-items:baseline}
.card .d .hand{font-size:24px;color:var(--c)}
.lined{background:repeating-linear-gradient(var(--paper) 0 31px,#9cc7e6 31px 32px);padding-top:6px}
.stack .card{margin-bottom:-6px;padding:12px 16px}.stack .card h2{font-size:24px}
.stack .card span{font-size:14px}
.big h2{font-size:40px}
.note{position:absolute;right:14px;top:10px;font-size:26px;color:var(--pink);transform:rotate(6deg)}
table{width:100%;border-collapse:collapse;margin-top:6px}td{height:32px;vertical-align:bottom;padding:0 0 2px}td.a{text-align:right;padding-right:12px;font-weight:700;white-space:nowrap;width:96px}
td .hand{font-size:21px;color:var(--blue)}
.ctl{display:flex;gap:8px;align-items:center;margin:12px 0 2px}.ctl button{width:38px;height:38px;border-radius:50%;border:2px solid var(--ink);background:var(--yellow);font:700 22px 'Zilla Slab';color:var(--ink)}
.ctl b{font-size:22px}
.stamp{display:inline-block;border:2px solid var(--pink);color:var(--pink);padding:0 6px;border-radius:4px;font-weight:700;transform:rotate(-2deg);font-variant-numeric:tabular-nums}
ul.pl{list-style:none;padding:0;margin:8px 0 0}ul.pl li{display:grid;grid-template-columns:66px 1fr;gap:10px;align-items:baseline;min-height:32px}
ul.pl li.r .stamp{border-color:var(--blue);color:var(--blue)}ul.pl small{color:#666}
input{font:700 16px 'Zilla Slab';border:2px solid var(--ink);border-radius:6px;padding:4px 6px;background:#fff;color:var(--ink)}
.btn{margin-top:12px;width:100%;padding:11px;border:2px solid var(--ink);border-radius:8px;background:var(--pink);color:#fff;font:700 17px 'Zilla Slab';box-shadow:3px 3px 0 var(--ink)}
.why{flex:1;min-width:260px;max-width:60ch}.why h3{font:700 26px 'Zilla Slab';margin:0 0 6px}.why li{margin:5px 0}
</style></head><body>
<div class="intro"><h1>C · Karteikasten</h1><p>Wie ein bunter Rezept-Karteikasten im Risodruck-Look: Kategorien als Reiter, jedes Rezept eine Karte auf Linienpapier. Notizen in Handschrift (Schätzungen, deine Bewertung, Hinweise von mir), Uhrzeiten als Stempel.</p></div>
<div class="screens">
<div class="box"><div class="tabs"><span style="background:var(--blue)">Brot</span><span style="background:var(--pink)">Süß</span><span style="background:var(--green)">Herzhaft</span><span style="background:var(--ink)">Bar</span></div>
<div class="stack" id="list"></div>
<div class="card" style="--c:var(--green);margin-top:22px"><div class="d"><h2>Inspiration</h2><span class="hand" style="font-size:22px;color:var(--green)">heute vielleicht …</span></div><div class="hand" style="font-size:34px;margin-top:4px">Geschmorter Spitzkohl</div><button class="btn" style="background:var(--green)">Noch eine Idee</button></div></div>
<div class="box">
<div class="card big lined" style="--c:var(--blue)"><span class="note hand">8/10!</span><h2>Ciabatta</h2>
<div class="ctl"><button id="mi">−</button><b id="mo"></b><button id="pl">+</button><span class="hand" style="font-size:22px;color:var(--blue)" id="br"></span></div>
<table id="zt"></table></div>
<div class="card lined" style="--c:var(--pink)"><div class="d"><h2>Zeitplan</h2></div>
<div style="margin:8px 0">fertig am <input type="datetime-local" id="tg" value="2026-12-19T19:00"></div>
<ul class="pl" id="tl"></ul><button class="btn">In den Kalender</button></div>
</div>
<div class="why"><h3>Was hier mutig ist</h3><ul>
<li>Volle Farbe im Hintergrund statt Weiß. Die <b>Kategorien sind Karteireiter</b> in eigener Farbe, die Karten haben einen kräftigen farbigen Versatz statt Schatten.</li>
<li>Handschrift für alles „Menschliche“: deine Note, „geschätzt“, Rechenhinweise wie „≈ 1½ Brote“.</li>
<li>Uhrzeiten als <b>Stempel</b>: Pink heißt etwas tun, Blau heißt warten.</li>
<li>Die Inspirations-Karte zieht per Knopf ein Gericht aus deiner Ideen-Liste.</li>
<li>Nachteil: Der verspielteste der drei Entwürfe. Auf Dauer kann er unruhig wirken, Dunkelmodus wäre eigene Arbeit.</li></ul></div>
</div>
<script>%CORE%
const L=%LIST%;const col={Brot:'var(--blue)','Süß':'var(--pink)',Herzhaft:'var(--green)',Cocktails:'var(--ink)'};
document.getElementById('list').innerHTML=L.map(([n,c,d,t])=>`<div class="card" style="--c:${col[c]}"><div class="d"><h2>${n}</h2><span class="hand">${t}</span></div><span>${d}</span></div>`).join('');
function zt(){document.getElementById('mo').textContent=mehl.toLocaleString('de-DE')+' g Mehl';document.getElementById('br').textContent='≈ '+brote().toLocaleString('de-DE')+' Brot'+(brote()==1?'':'e');
 document.getElementById('zt').innerHTML=rows().map(r=>`<tr><td class="a">${r.a} ${r.e}</td><td>${r.n} ${r.p!=null?`<span class="hand">${r.p} %</span>`:''}${r.extra?` <span class="hand">= ${r.extra}</span>`:''}</td></tr>`).join('')}
document.getElementById('mi').onclick=()=>{mehl=Math.max(250,mehl-250);zt()};document.getElementById('pl').onclick=()=>{mehl=Math.min(2000,mehl+250);zt()};
function draw(){const p=plan(new Date(document.getElementById('tg').value||'2026-12-19T19:00'));document.getElementById('tl').innerHTML=p.map(x=>`<li class="${x.k=='r'?'r':''}"><span><span class="stamp">${hm(x.t)}</span></span><span>${x.s} <small>${dur(x.m)}${x.k=='p'?', nebenher':''}</small></span></li>`).join('')}
document.getElementById('tg').oninput=draw;zt();draw();
</script></body></html>"""

import json
L = json.dumps(LIST, ensure_ascii=False)
for name, tpl, fonts in [("A-gaerzeit", A, ["Big+Shoulders+Display", "IBM+Plex+Sans+Condensed"]),
                         ("B-waage", B, ["Bricolage+Grotesque"]),
                         ("C-kartei", C, ["Zilla+Slab", "Caveat"])]:
    html = tpl.replace("%FONTS%", "\n".join(f(x) for x in fonts)).replace("%CORE%", CORE).replace("%LIST%", L)
    (OUT / f"design-{name}.html").write_text(html)
    print(name, len(html))
