#!/usr/bin/env python3
"""Drei ruhige Design-Varianten nebeneinander (eine Card)."""
import sys, pathlib
F = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
fonts = "\n".join((F / f"{n}.inline").read_text() for n in ["Newsreader", "Atkinson+Hyperlegible", "Fraunces", "Young+Serif", "Instrument+Sans"])
HTML = r"""<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>
%FONTS%
*{box-sizing:border-box}
body{margin:0;background:#f2f3f1;color:#222;font:15px/1.5 'Instrument Sans',sans-serif;padding:18px}
.head{max-width:66ch;margin-bottom:16px}.head h1{font:600 22px/1.2 'Instrument Sans';margin:0 0 4px}.head p{margin:0;color:#555}
.cols{display:flex;gap:18px;flex-wrap:wrap;align-items:flex-start}
.col{width:330px;max-width:100%}
.col>h2{font:600 16px 'Instrument Sans';margin:0 0 2px}.col>p{margin:0 0 10px;color:#666;font-size:13.5px;min-height:3.2em}
.ph{background:#fff;border-radius:22px;padding:22px 20px 24px;box-shadow:0 0 0 1px #dcdedb}
.list{margin:0 0 22px;padding:0;list-style:none}.list li{display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:7px 0}
.list small{white-space:nowrap}
table{width:100%;border-collapse:collapse}
td{padding:4px 0;vertical-align:baseline}
.scale{display:flex;align-items:center;gap:8px;margin:12px 0 14px}
.scale button{width:32px;height:32px;border-radius:50%;padding:0;display:grid;place-items:center;cursor:pointer;flex:none}.scale button svg{width:14px;height:14px;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}
.plan{margin-top:22px}
.plan input{font:inherit;font-size:14px;padding:4px 6px;border-radius:6px}
.plan ol{list-style:none;padding:0;margin:10px 0 0}.plan li{display:grid;grid-template-columns:50px 1fr;gap:8px;padding:3px 0}
.plan .cal{margin-top:14px;font:inherit;font-weight:600;padding:9px 14px;border-radius:10px;cursor:pointer}

/* ---------- 1 Kladde */
.v1 .ph{font-family:'Newsreader',serif;font-size:16.5px;line-height:1.55;color:#22392F}
.v1 .list li{border-bottom:1px solid #E6EAE7}.v1 .list b{font-weight:400;font-size:19px}.v1 .list small{color:#7C8A83;font-style:italic;font-size:14.5px}
.v1 h3{font-weight:400;font-size:38px;line-height:1.05;margin:0 0 4px;letter-spacing:-.01em}
.v1 .sub{font-style:italic;color:#7C8A83;margin:0}
.v1 .m{position:relative}
.v1 .m:before{content:"";position:absolute;left:84px;top:0;bottom:0;width:1px;background:#E3A79B}
.v1 td.a{width:84px;padding-right:12px;text-align:right;font-variant-numeric:lining-nums tabular-nums;font-weight:600}
.v1 td.n{padding-left:12px}.v1 td.n em{color:#7C8A83;font-size:14px}
.v1 .scale{font-style:italic}.v1 .scale button{border:1px solid #22392F;background:none;color:#22392F}
.v1 .plan li{grid-template-columns:84px 1fr;gap:0}.v1 .plan time{text-align:right;padding-right:12px;font-variant-numeric:lining-nums tabular-nums}
.v1 .plan li span{padding-left:12px}.v1 .plan li.r span{font-style:italic;color:#7C8A83}
.v1 .plan input{border:1px solid #C9D2CD;color:#22392F;background:#fff}
.v1 .plan .cal{background:#22392F;color:#fff;border:none;font-family:'Newsreader';font-size:16px}
.v1 .k{font-style:italic;color:#7C8A83;margin:20px 0 6px;font-size:15px}

.v1 .label{text-align:center;border:1.5px solid #22392F;border-radius:14px;padding:4px;margin:0 6px 6px}
.v1 .label div{border:1px solid #22392F;border-radius:10px;padding:12px 8px 10px}
.v1 .label h3{font-family:'Young Serif';font-size:32px;line-height:1.1;margin:0}
.v1 .label .sub{font-size:15px}
.v1 .scale{justify-content:center}
/* ---------- 2 Emaille */
.v2 .ph{font-family:'Atkinson Hyperlegible',sans-serif;color:#1E2A3A;box-shadow:inset 0 0 0 4px #2D5DA8,0 0 0 1px #dcdedb;border-radius:26px}
.v2 .list li{padding:8px 0;border-bottom:1px dashed #C7D3E6}.v2 .list b{font-family:'Fraunces';font-weight:600;font-size:18px}.v2 .list small{color:#6A7A92}
.v2 h3{font-family:'Fraunces';font-weight:600;font-size:34px;line-height:1.05;margin:0 0 2px;font-variation-settings:'opsz' 96}
.v2 .sub{color:#6A7A92;margin:0}
.v2 td{display:flex;gap:6px;align-items:baseline;padding:5px 0}
.v2 td .n{order:1}.v2 td .dots{order:2;flex:1;border-bottom:2px dotted #B8C6DD;transform:translateY(-4px)}.v2 td .a{order:3;font-weight:700;white-space:nowrap}
.v2 td em{font-style:normal;color:#6A7A92;font-size:13px}
.v2 .scale{background:#EEF3FB;border-radius:999px;padding:5px 6px;justify-content:space-between}
.v2 .scale button{border:none;background:#2D5DA8;color:#fff}
.v2 .plan h4,.v1 h4,.v3 h4{margin:0 0 6px}
.v2 .plan h4{font-family:'Fraunces';font-weight:600;font-size:20px}
.v2 .plan input{border:2px solid #2D5DA8;color:#1E2A3A}
.v2 .plan time,.v2 td .a,.v2 .scale span,.v2 .sub{font-family:'Instrument Sans'}.v2 .plan time{font-weight:700;color:#2D5DA8}.v2 .plan li.r span{color:#6A7A92}
.v2 .plan .cal{background:#2D5DA8;color:#fff;border:none}

/* ---------- 3 Etikett */
.v3 .ph{color:#2E331F}
.v3 .list li{border-bottom:1px solid #E7E9DF}.v3 .list b{font-weight:600}.v3 .list small{color:#7D8468}
.v3 .label{text-align:center;border:1.5px solid #5A6A2E;border-radius:14px;padding:4px;margin:0 6px 6px}
.v3 .label div{border:1px solid #5A6A2E;border-radius:10px;padding:12px 8px 10px}
.v3 h3{font-family:'Young Serif';font-weight:400;font-size:32px;line-height:1.1;margin:0;color:#3F4B1D}
.v3 .sub{color:#7D8468;margin:2px 0 0;font-size:13.5px}
.v3 td.a{width:86px;text-align:right;padding-right:14px;font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}
.v3 td.n em{font-style:normal;color:#7D8468;font-size:13px}
.v3 tr+tr td{border-top:1px solid #EEF0E8}
.v3 .scale{justify-content:center}.v3 .scale button{border:1.5px solid #5A6A2E;background:#fff;color:#3F4B1D}
.v3 .plan h4{font-family:'Young Serif';font-weight:400;font-size:20px;color:#3F4B1D}
.v3 .plan input{border:1.5px solid #5A6A2E;color:#2E331F}
.v3 .plan time{font-weight:600}.v3 .plan li.r span{color:#7D8468}
.v3 .plan .cal{background:#5A6A2E;color:#fff;border:none}
.why{margin-top:22px;max-width:70ch;color:#333}.why li{margin:4px 0}
</style></head><body>
<div class="head"><h1>Rezepte: drei ruhige Varianten</h1><p>Gleicher Inhalt, jeweils nur eine kleine Besonderheit. Kein Foto nötig. Die Knöpfe funktionieren.</p></div>
<div class="cols">
<div class="col v1"><h2>1 Kladde</h2><p>Wie ein sauber geführtes Kochheft. Eine feine rote Randlinie trennt Mengen von Zutaten, die Schrift ist eine ruhige Buchschrift.</p><div class="ph" data-v="1"></div></div>
<div class="col v2"><h2>2 Emaille</h2><p>Blauer Rand wie bei einem Emailleteller. Zutaten mit gepunkteter Linie zur Menge wie auf einer Speisekarte, sonst schlicht.</p><div class="ph" data-v="2"></div></div>
<div class="col v3"><h2>3 Etikett</h2><p>Der Titel sitzt auf einem Etikett wie auf einem Einmachglas, darunter alles schlicht in Olivgrün.</p><div class="ph" data-v="3"></div></div>
</div>
<ul class="why">
<li>Hinter allen drei Varianten steckt dieselbe App, nur die Optik unterscheidet sich. Mischen geht (z. B. Schrift von 1, Rand von 2).</li>
<li>Dunkelmodus ist bei allen drei leicht machbar.</li>
</ul>
<script>
const Z=[[290,'g','Mehl 550',1],[210,'g','Mehl 1050',1],[400,'g','Wasser'],[21,'g','Frischhefe'],[1,'TL','Zucker, gehäuft'],[0.67,'TL','Salz'],[4,'EL','Rapsöl'],[1,'TL','Oregano, gehäuft']];
const S=[['Kneten',10],['Gehen lassen',90,1],['Salz, Öl, Oregano einkneten',10],['Gehen lassen',60,1],['Falten und formen',5],['Gehen lassen',30,1],['Backen, 220 °C',25]];
const LIST=[['Ciabatta','3½ Std.'],['Kaiserschmarrn','45 Min.'],['Sarme','4 Std.']];
const FR={0.25:'¼',0.33:'⅓',0.5:'½',0.67:'⅔',0.75:'¾'};
function frac(v){let i=Math.floor(v),f=v-i;const c=[0,.25,.33,.5,.67,.75,1];let r=c.reduce((a,b)=>Math.abs(b-f)<Math.abs(a-f)?b:a);if(r==1){i++;r=0}return r?(i||'')+FR[r]:String(i)}
const amt=(v,u)=>u=='g'?(v>=100?Math.round(v/5)*5:Math.round(v)).toLocaleString('de-DE')+' g':frac(v)+' '+u;
const hm=d=>d.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit'});
const dur=m=>m>=60?(m/60).toLocaleString('de-DE')+' Std.':m+' Min.';
function render(el,b,tg){const v=el.dataset.v,k=b/2*1;const mehl=b*250;
 const rows=Z.map(([x,u,n,fl])=>{return{a:amt(x*b/2,u),n,p:u=='g'?Math.round(x/5)+' %':'',h:n=='Frischhefe'?frac(x*b/2/42)+' Würfel':''}});
 const note=r=>[r.p,r.h].filter(Boolean).join(', ');
 let tab;
 if(v=='2')tab=rows.map(r=>`<tr><td><span class="n">${r.n}${note(r)?` <em>${note(r)}</em>`:''}</span><span class="dots"></span><span class="a">${r.a}</span></td></tr>`).join('');
 else tab=rows.map(r=>`<tr><td class="a">${r.a}</td><td class="n">${r.n}${note(r)?` <em>${note(r)}</em>`:''}</td></tr>`).join('');
 let t=new Date(tg).getTime();const p=[];for(let i=S.length-1;i>=0;i--){t-=S[i][1]*60000;p.unshift([new Date(t),...S[i]])}
 p.splice(p.length-1,0,[new Date(p[p.length-1][0]-30*60000),'Ofen vorheizen',30,0]);
 const pl=p.map(([d,s,m,r])=>`<li class="${r?'r':''}"><time>${hm(d)}</time><span>${s}, ${dur(m)}</span></li>`).join('')+`<li><time>${hm(new Date(tg))}</time><span>fertig</span></li>`;
 const qty=`${b/2==1?'1 Brot':(b/2).toLocaleString('de-DE')+' Brote'} (${mehl.toLocaleString('de-DE')} g Mehl)`;
 const title=(v=='3'||el.dataset.label)?`<div class="label"><div><h3>Ciabatta</h3><p class="sub">80 % Wasser, Versuch 4</p></div></div>`:`<h3>Ciabatta</h3><p class="sub">80 % Wasser, Versuch 4</p>`;
 el.innerHTML=`<ul class="list">${LIST.map(([n,d])=>`<li><b>${n}</b><small>${d}</small></li>`).join('')}</ul>${title}
 <div class="scale"><button data-d="-1" aria-label="weniger"><svg viewBox="0 0 14 14"><path d="M2 7h10"/></svg></button><span>${qty}</span><button data-d="1" aria-label="mehr"><svg viewBox="0 0 14 14"><path d="M2 7h10M7 2v10"/></svg></button></div>
 ${v=='1'?'<div class="m"><table>'+tab+'</table></div>':'<table>'+tab+'</table>'}
 <div class="plan">${v=='1'?'<p class="k">Zeitplan, fertig am</p>':'<h4>Zeitplan</h4>'}<input type="datetime-local" value="${tg}" aria-label="fertig am">${v=='1'?'<div class="m"><ol>'+pl+'</ol></div>':'<ol>'+pl+'</ol>'}<button class="cal">In den Kalender</button></div>`;
 el.querySelectorAll('.scale button').forEach(x=>x.onclick=()=>render(el,Math.max(1,b+ +x.dataset.d),tg));
 el.querySelector('input').onchange=e=>render(el,b,e.target.value||tg);
}
document.querySelectorAll('.ph').forEach(el=>render(el,2,'2026-12-19T19:00'));
</script></body></html>"""
(OUT / "design-ruhig.html").write_text(HTML.replace("%FONTS%", fonts))
import re
one = re.sub(r'<div class="cols">.*?</div>\n</div>\n<ul class="why">.*?</ul>', '<div class="cols"><div class="col v1"><div class="ph" data-v="1" data-label="1"></div></div>'
  '<div class="col v1"><div class="ph" data-v="1" data-label="1" id="b"></div></div></div>', HTML, flags=re.S)
one = one.replace('<h1>Rezepte: drei ruhige Varianten</h1><p>Gleicher Inhalt, jeweils nur eine kleine Besonderheit. Kein Foto nötig. Die Knöpfe funktionieren.</p>',
  '<h1>Rezepte: Kladde mit Etikett</h1><p>Variante 1 mit dem Titel aus 3, die Knöpfe sind jetzt zentriert. Rechts steht dasselbe Rezept, auf 3 Brote hochgerechnet.</p>')
one = one.replace("document.querySelectorAll('.ph').forEach(el=>render(el,2,'2026-12-19T19:00'));",
  "document.querySelectorAll('.ph').forEach(el=>render(el,el.id=='b'?6:2,'2026-12-19T19:00'));")
(OUT / "design-kladde.html").write_text(one.replace("%FONTS%", fonts)); print("ok")
