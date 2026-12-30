// Rezepte – statische App. Daten: data.json (erzeugt von build.py aus rezepte/**/*.yaml).
'use strict';

const $app = document.getElementById('app');
const ICON = {
  minus: '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10"/></svg>',
  plus: '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M7 2v10"/></svg>',
  wach: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle class="kern" cx="12" cy="12" r="3"/></svg>',
};
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
let DATA = { rezepte: [], kategorien: [], spickzettel: [], inspiration: [] };
const state = { q: '', kat: '', faktor: {}, ballen: {}, ziel: {}, ab: {} };

// ---------- Zahlen
const BRUCH = { 0.25: '¼', 0.33: '⅓', 0.5: '½', 0.67: '⅔', 0.75: '¾' };
function bruch(v) {
  let i = Math.floor(v + 1e-9), f = v - i;
  let r = [0, 0.25, 0.33, 0.5, 0.67, 0.75, 1].reduce((a, b) => Math.abs(b - f) < Math.abs(a - f) ? b : a);
  if (r === 1) { i++; r = 0; }
  return r ? (i || '') + BRUCH[r] : String(i);
}
const zahl = v => v.toLocaleString('de-DE', { maximumFractionDigits: 1 });
function menge(v, e) {
  if (v == null) return '';
  if (e === 'g' || e === 'ml') {
    const r = v >= 100 ? Math.round(v / 5) * 5 : v >= 10 ? Math.round(v) : Math.round(v * 2) / 2;
    if (e === 'ml' && r >= 1000) return zahl(r / 1000) + ' l';
    if (e === 'g' && r >= 1000) return (r / 1000).toLocaleString('de-DE', { maximumFractionDigits: 2 }) + ' kg';
    return zahl(r) + ' ' + e;
  }
  if (e === 'cl') return zahl(Math.round(v * 2) / 2) + ' cl';
  if (!e) { // Stückzahlen: halbe erlaubt, sonst Spanne
    const r = Math.round(v * 2) / 2;
    return Number.isInteger(r) ? String(r) : `${Math.floor(r)}–${Math.ceil(r)}`;
  }
  return bruch(v) + ' ' + e;
}
function dauer(m) {
  if (m < 60) return m + ' Min.';
  const h = Math.floor(m / 60), r = m % 60;
  return r ? `${h} Std. ${r} Min.` : (h === 1 ? '1 Std.' : h + ' Std.');
}
const prozent = v => (v < 1 ? v.toLocaleString('de-DE', { maximumFractionDigits: 1 }) : Math.round(v)) + ' %';
const kurzzeit = m => m < 60 || m % 15 ? dauer(m) : bruch(m / 60) + ' Std.';
// Dauer eines Schritts; mit spanne [von, bis] als Bereich („30–60 Min.“, „1½–2 Std.“)
function schrittzeit({ dauer: d, spanne }) {
  if (!spanne) return kurzzeit(d);
  const [von, bis] = spanne;
  return von < 60 ? `${von}–${bis} Min.` : `${bruch(von / 60)}–${bruch(bis / 60)} Std.`;
}
const hm = d => d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' });
const tag = d => d.toLocaleDateString('de-DE', { weekday: 'short' });

// ---------- Übersicht
function uebersicht() {
  const q = state.q.trim().toLowerCase();
  const treffer = DATA.rezepte.map(r => {
    if (state.kat && r.kategorie !== state.kat) return null;
    if (!q) return { r };
    if (r.name.toLowerCase().includes(q)) return { r };
    const z = r.zutaten.find(z => z.name && z.name.toLowerCase().includes(q));
    return z ? { r, z } : null;
  }).filter(Boolean);
  let html = navi('r') + `<input class="search" type="search" placeholder="Suchen, auch nach Zutaten" aria-label="Rezepte durchsuchen" value="${esc(state.q)}">
  <div class="cats" role="group" aria-label="Kategorie">${[['', 'Alle'], ...DATA.kategorien.map(k => [k, k])].map(([k, t]) =>
    `<button type="button" data-kat="${esc(k)}" aria-pressed="${state.kat === k}">${esc(t)}</button>`).join('')}</div>`;
  for (const k of DATA.kategorien) {
    const liste = treffer.filter(t => t.r.kategorie === k);
    if (!liste.length) continue;
    html += `<p class="grp">${esc(k)}</p><ul class="list">` + liste.map(({ r, z }) =>
      `<li><a href="#/r/${r.id}"><b>${esc(r.name)}</b><small>${esc(r.zeitText)}</small></a>${z ? `<p class="treffer">in den Zutaten: ${esc(menge(z.menge, z.einheit))} ${esc(z.name)}</p>` : ''}</li>`).join('') + '</ul>';
  }
  if (!treffer.length) html += `<p class="leer" style="margin-top:24px">Nichts gefunden${q ? ` für „${esc(state.q)}“` : ''}. Schick mir ein Rezept, dann trage ich es ein.</p>`;
  $app.innerHTML = html;
  const s = $app.querySelector('.search');
  s.oninput = () => { state.q = s.value; const pos = s.selectionStart; uebersicht(); const n = $app.querySelector('.search'); n.focus(); n.setSelectionRange(pos, pos); };
  $app.querySelectorAll('.cats button').forEach(b => b.onclick = () => { state.kat = b.dataset.kat; uebersicht(); });
}
const navi = aktiv => `<nav class="nav"><a href="#/" ${aktiv === 'r' ? 'aria-current="page"' : ''}>Rezepte</a><a href="#/spickzettel" ${aktiv === 's' ? 'aria-current="page"' : ''}>Spickzettel</a><a href="#/inspiration" ${aktiv === 'i' ? 'aria-current="page"' : ''}>Inspiration</a></nav>`;

// ---------- Rezept
// Teige mit ballen: true: +/− oben ändert das Mehl, der zweite Regler teilt den fertigen Teig auf.
const MEHL_SCHRITT = 250;
const teigGewicht = r => r.teigGewicht * (state.faktor[r.id] ?? 1);
const ballenZahl = r => state.ballen[r.id] ?? r.menge.zahl;
const ballenText = r => `${ballenZahl(r)} Ballen à ${Math.round(teigGewicht(r) / ballenZahl(r))} g`;
// Schritte mit eingesetzter Teilung ({ballen} → „3 Ballen à 280 g“)
function schritteVon(r) {
  if (!r.ballen) return r.schritte;
  const ein = t => t && t.replace('{ballen}', ballenText(r));
  return r.schritte.map(s => ({ ...s, text: ein(s.text), kurz: ein(s.kurz) }));
}
function setzeFaktor(r, f) {
  const alt = teigGewicht(r) / ballenZahl(r);
  state.faktor[r.id] = f;
  // Ballenzahl wächst mit, damit die Ballen etwa gleich schwer bleiben
  if (r.ballen) state.ballen[r.id] = Math.max(1, Math.round(teigGewicht(r) / alt));
}
function rezept(r) {
  const f = state.faktor[r.id] ?? 1;
  const m = r.menge, anzahl = m.zahl * f;
  const einheit = anzahl === 1 ? m.einheit : (m.mehrzahl || m.einheit);
  let txt = `${zahl(anzahl)} ${esc(einheit)}`;
  if (r.ballen) txt = `${menge(r.mehlBasis * f, 'g')} Mehl`;
  else if (r.teig) txt += ` (${menge(r.mehlBasis * f, 'g')} Mehl)`;
  if (m.geschaetzt) txt += ' <span class="est">geschätzt</span>';
  const minF = r.ballen ? MEHL_SCHRITT / r.mehlBasis : m.schritt / m.zahl;

  const zeile = z => {
    if (z.gruppe) return `<tr class="g"><td class="a"></td><td class="n">${esc(z.gruppe)}</td></tr>`;
    const extra = [...z.notizen];
    if (r.teig && z.menge != null && z.einheit === 'g') extra.unshift(prozent(z.menge / r.mehlBasis * 100));
    if (/frischhefe/i.test(z.name) && z.einheit === 'g' && z.menge * f >= 5) extra.push(bruch(z.menge * f / 42) + ' Würfel');
    return `<tr><td class="a">${esc(menge(z.menge == null ? null : z.menge * f, z.einheit))}</td><td class="n">${esc(z.name)}${extra.length ? ` <em>${esc(extra.join(', '))}</em>` : ''}</td></tr>`;
  };
  const tabelle = (l, summe = '') => `<div class="m"><table class="zt">${l.map(zeile).join('')}${summe}</table></div>`;

  let html = `<div class="top"><a class="back" href="#/">‹ Rezepte</a>${'wakeLock' in navigator ? `<button type="button" class="wach" aria-pressed="${!!wake.lock}" aria-label="Bildschirm anlassen">${ICON.wach}<span>${wake.lock ? 'bleibt an' : ''}</span></button>` : ''}</div>
  <div class="label"><div><h1>${esc(r.name)}</h1>${r.untertitel ? `<p>${esc(r.untertitel)}</p>` : ''}</div></div>
  <div class="scale"><button type="button" data-d="-1" aria-label="weniger" ${f - minF < minF - 1e-9 ? 'disabled' : ''}>${ICON.minus}</button><span>${txt}</span><button type="button" data-d="1" aria-label="mehr">${ICON.plus}</button></div>`;
  if (r.hinweis) html += `<p class="hinweis">${esc(r.hinweis)}</p>`;
  if (r.ballen) { // Teig bis zur ersten Gruppe, dann Gesamtgewicht und Teilung, dann der Rest
    const g = r.zutaten.findIndex(z => z.gruppe), ende = g < 0 ? r.zutaten.length : g;
    html += tabelle(r.zutaten.slice(0, ende), `<tr class="luft"><td class="a"></td><td class="n"></td></tr><tr class="sum"><td class="a">${menge(teigGewicht(r), 'g')}</td><td class="n">Teig gesamt</td></tr>`)
      + `<div class="scale teilen"><button type="button" data-n="-1" aria-label="weniger Ballen" ${ballenZahl(r) <= 1 ? 'disabled' : ''}>${ICON.minus}</button><span>${ballenText(r)}</span><button type="button" data-n="1" aria-label="mehr Ballen">${ICON.plus}</button></div>`;
    if (ende < r.zutaten.length) html += tabelle(r.zutaten.slice(ende));
  } else html += tabelle(r.zutaten);

  if (r.plan) html += planHtml(r);
  else if (r.schritte.length) html += `<p class="k">Zubereitung</p><div class="m"><ol class="st">${schritteVon(r).map((s, i) =>
    `<li class="${s.ruhe ? 'r' : ''}"><span class="nr">${i + 1}</span><span>${esc(s.text)}${s.dauer ? `, ${s.spanne ? schrittzeit(s) : dauer(s.dauer)}` : ''}</span></li>`).join('')}</ol></div>`;
  if (r.notiz) html += `<p class="notiz">${esc(r.notiz)}</p>`;
  if (r.quelle) html += `<p class="quelle">Quelle: ${/^https?:/.test(r.quelle) ? `<a href="${esc(r.quelle)}" rel="noopener" target="_blank">${esc(new URL(r.quelle).hostname.replace(/^www\./, ''))}</a>` : esc(r.quelle)}</p>`;
  $app.innerHTML = html;

  $app.querySelectorAll('.scale [data-d]').forEach(b => b.onclick = () => {
    setzeFaktor(r, Math.max(minF, Math.round((f + b.dataset.d * minF) * 1000) / 1000)); rezept(r);
  });
  $app.querySelectorAll('.scale [data-n]').forEach(b => b.onclick = () => {
    state.ballen[r.id] = Math.max(1, ballenZahl(r) + Number(b.dataset.n)); rezept(r);
  });
  const w = $app.querySelector('.wach'); if (w) w.onclick = async () => { await wake.toggle(); rezept(r); };
  const inp = $app.querySelector('.plan input');
  if (inp) inp.onchange = () => { if (inp.value) { state.ziel[r.id] = inp.value; delete state.ab[r.id]; rezept(r); } };
  $app.querySelectorAll('.plan [data-ab]').forEach(b => b.onclick = () => { abJetzt(r, Number(b.dataset.ab)); rezept(r); });
  const cal = $app.querySelector('.plan .kal');
  if (cal) cal.onclick = () => ics(r, planen(r));
}

// Zeitplan: vom Zielzeitpunkt rückwärts; parallel-Schritte enden mit dem Start des nächsten Schritts.
function zielwert(r) {
  if (state.ziel[r.id]) return state.ziel[r.id];
  // Vorschlag: heute 18 Uhr, sonst morgen 18 Uhr (wenn der Start schon vorbei wäre)
  const d = new Date(); d.setHours(18, 0, 0, 0);
  if (d - r.zeit * 60000 < Date.now()) d.setDate(d.getDate() + 1);
  return lokal(d);
}
// Wert für datetime-local
function lokal(d) {
  const p = n => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}T${p(d.getHours())}:${p(d.getMinutes())}`;
}
// Schritt i beginnt jetzt: Ziel = jetzt + Restzeit. Frühere Schritte gelten als erledigt.
function abJetzt(r, i) {
  const rest = r.schritte.slice(i).reduce((sum, s, j) => sum + (s.parallel && j > 0 ? 0 : s.dauer), 0);
  state.ziel[r.id] = lokal(new Date(Date.now() + rest * 60000));
  state.ab[r.id] = i;
}
function planen(r) {
  const ziel = new Date(zielwert(r));
  let t = ziel.getTime();
  const out = [], alle = schritteVon(r);
  for (let i = alle.length - 1; i >= 0; i--) {
    const s = alle[i];
    if (s.parallel) { const next = out[0]; out.unshift({ ...s, start: new Date(next.start - s.dauer * 60000) }); continue; }
    t -= (s.dauer || 0) * 60000;
    out.unshift({ ...s, start: new Date(t) });
  }
  return { ziel, schritte: out };
}
function planHtml(r) {
  const { ziel, schritte } = planen(r);
  const ab = state.ab[r.id] ?? 0;
  const mehrtaegig = schritte[ab].start.toDateString() !== ziel.toDateString();
  const zeit = d => (mehrtaegig ? tag(d) + ' ' : '') + hm(d);
  return `<div class="plan"><p class="k">${esc(r.zeitText)} gesamt${r.ruheText ? `, davon ${esc(r.ruheText)} Gehzeit` : ''}</p>
  <label class="k">Fertig am <input type="datetime-local" value="${zielwert(r)}"></label>
  <button type="button" class="knopf leise" data-ab="0">Jetzt beginnen</button>
  <div class="m"><ol>${schritte.map((s, i) => `<li class="${s.ruhe ? 'r' : ''}${i < ab ? ' vorbei' : ''}"><span class="t">${schrittzeit(s)}${i < ab ? '' : `<time>${zeit(s.start)}</time>`}</span><span>${esc(s.text)}${i ? ` <button type="button" class="ab" data-ab="${i}" aria-label="ab hier: ${esc(s.kurz || s.text)}">ab hier</button>` : ''}</span></li>`).join('')}
  <li><span class="t">${zeit(ziel)}</span><span>fertig</span></li></ol></div>
  ${schritte.some((s, i) => s.ruhe && i >= ab) ? '<button type="button" class="knopf kal">Gehzeiten in den Kalender</button>' : ''}</div>`;
}

// .ics: ein Termin je Gehzeit, Erinnerung am Ende (ohne Zeitzone = Ortszeit des Handys).
// Die aktiven Schritte bis zur nächsten Gehzeit stehen in der Beschreibung.
function ics(r, { ziel, schritte }) {
  const p = n => String(n).padStart(2, '0');
  const f = d => `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}T${p(d.getHours())}${p(d.getMinutes())}00`;
  const now = new Date(), stamp = `${now.getUTCFullYear()}${p(now.getUTCMonth() + 1)}${p(now.getUTCDate())}T${p(now.getUTCHours())}${p(now.getUTCMinutes())}00Z`;
  const t = s => s.replace(/[\\;,]/g, m => '\\' + m).replace(/\n/g, '\\n');
  const kurz = s => s.kurz || s.text;
  const ev = schritte.map((s, i) => {
    if (!s.ruhe || i < (state.ab[r.id] ?? 0)) return null;
    const rest = schritte.slice(i + 1), naechste = rest.findIndex(x => x.ruhe);
    const folge = naechste < 0 ? rest : rest.slice(0, naechste);
    const danach = folge.filter(x => !x.parallel).map(kurz);
    const text = [
      ...(s.spanne ? [`Gehzeit ${schrittzeit(s)}`] : []),
      ...folge.filter(x => x.parallel).map(x => `${hm(x.start)} Uhr: ${kurz(x)}`),
      ...(danach.length ? [`Danach: ${danach.join('; ')}`] : []),
    ].join('\n');
    const titel = t(`${r.name}: ${kurz(s)}`);
    return [
      'BEGIN:VEVENT', `UID:${r.id}-${f(ziel)}-${i}@rezepte`, `DTSTAMP:${stamp}`,
      `DTSTART:${f(s.start)}`, `DTEND:${f(new Date(s.start.getTime() + s.dauer * 60000))}`,
      `SUMMARY:${titel}`, `DESCRIPTION:${t(text)}`,
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER;RELATED=END:PT0M', `DESCRIPTION:${titel}`, 'END:VALARM', 'END:VEVENT',
    ].join('\r\n');
  }).filter(Boolean);
  const body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//rezepte//DE', 'CALSCALE:GREGORIAN', ...ev, 'END:VCALENDAR'].join('\r\n');
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([body], { type: 'text/calendar' }));
  a.download = `${r.id}.ics`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}

// ---------- Bildschirm anlassen (Wake Lock)
const wake = {
  lock: null,
  async toggle() {
    if (this.lock) { this.wanted = false; await this.lock.release(); this.lock = null; return; }
    this.wanted = true;
    try { this.lock = await navigator.wakeLock.request('screen'); this.lock.onrelease = () => { this.lock = null; }; }
    catch { this.lock = null; }
  },
};
document.addEventListener('visibilitychange', async () => {
  if (document.visibilityState === 'visible' && wake.wanted && !wake.lock) await wake.toggle();
});

// ---------- Spickzettel: Nachschlagetabellen (Verhältnisse, Garzeiten), ohne Zeitplan und Portionen
function spickListe() {
  const l = DATA.spickzettel || [];
  $app.innerHTML = navi('s') + (l.length ? `<ul class="list">${l.map(s =>
    `<li><a href="#/s/${s.id}"><b>${esc(s.name)}</b><small>${esc(s.untertitel)}</small></a></li>`).join('')}</ul>`
    : '<p class="leer">Noch keine Spickzettel. Schick mir eine Tabelle.</p>');
}
function spickzettel(s) {
  $app.innerHTML = `<div class="top"><a class="back" href="#/spickzettel">‹ Spickzettel</a></div>
  <div class="label"><div><h1>${esc(s.name)}</h1>${s.untertitel ? `<p>${esc(s.untertitel)}</p>` : ''}</div></div>
  <table class="spick"><thead><tr>${s.spalten.map(x => `<th>${esc(x)}</th>`).join('')}</tr></thead>
  <tbody>${s.zeilen.map(z => `<tr>${z.map(x => `<td>${esc(x)}</td>`).join('')}</tr>`).join('')}</tbody></table>`
    + (s.notiz ? `<p class="notiz">${esc(s.notiz)}</p>` : '')
    + (s.quelle ? `<p class="quelle">Quelle: ${esc(s.quelle)}</p>` : '');
}

// ---------- Inspiration
function inspiration(zufall) {
  const l = DATA.inspiration;
  if (!l.length) { $app.innerHTML = navi('i') + '<p class="leer">Noch keine Ideen. Schick mir welche.</p>'; return; }
  state.idee = zufall || state.idee == null ? Math.floor(Math.random() * l.length) : state.idee;
  const i = l[state.idee];
  $app.innerHTML = navi('i') + `<p class="k" style="margin-top:6px">Heute vielleicht</p><p class="pick">${esc(i.name)}</p>
  <button type="button" class="knopf leise">Andere Idee</button>
  <ul class="ideen">${l.map(x => `<li>${x.link ? `<a href="${esc(x.link)}" target="_blank" rel="noopener">${esc(x.name)}</a> <em>${esc(new URL(x.link).hostname.replace(/^www\./, ''))}</em>` : esc(x.name)}</li>`).join('')}</ul>`;
  $app.querySelector('.knopf').onclick = () => inspiration(true);
}

// ---------- Routing
function route() {
  const h = location.hash;
  if (h.startsWith('#/r/')) {
    const r = DATA.rezepte.find(x => x.id === decodeURIComponent(h.slice(4)));
    if (r) { document.title = r.name + ' · Rezepte'; rezept(r); window.scrollTo(0, 0); return; }
  }
  if (h.startsWith('#/s/')) {
    const s = (DATA.spickzettel || []).find(x => x.id === decodeURIComponent(h.slice(4)));
    if (s) { document.title = s.name + ' · Spickzettel'; spickzettel(s); window.scrollTo(0, 0); return; }
  }
  document.title = 'Rezepte';
  if (h === '#/inspiration') inspiration(); else if (h === '#/spickzettel') spickListe(); else uebersicht();
}
window.addEventListener('hashchange', route);

fetch('data.json', { cache: 'no-cache' }).then(r => r.json()).then(d => { DATA = d; route(); })
  .catch(() => { $app.innerHTML = '<p class="leer">Rezepte konnten nicht geladen werden (data.json fehlt). build.py ausführen.</p>'; });
