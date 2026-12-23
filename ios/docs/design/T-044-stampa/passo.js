// T-044: il passo di Slo, per il video e per Rive. Solo forme e uno scheletro: radice -> bacino -> guscio -> collo -> testa; due gambe con caviglia e punta; due braccia; coda.
// Regole: 1) nessun arto ha un capo in vista: le gambe escono da sotto l'orlo del guscio, le braccia da sotto il mento, la coda da dietro.
//         2) il piede in appoggio e' fermo sulla strada: ruota sul tallone, poi sta piatto, poi ruota sulla punta. Il mondo va a VELO unita' per ciclo.
//         3) testa, guscio, avambracci e coda arrivano un filo dopo il bacino.
// Unita' di slo.js: origine a terra sotto il bacino, y verso il basso. Un ciclo (fase 0..1) = due passi; a 0 tocca terra il tallone vicino.
const PS = { S: 24, D: .60, H: 13, bacino: 52, piega: 12, molla: 3.1, tacco: 20, punta: 50 }, VELO = 2 * PS.S / PS.D;      // S mezzo passo, D quota di appoggio, H alzata
const giro = (x, y, g) => { const a = g * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return [x * c - y * s, x * s + y * c]; };      // g in senso orario, come in SVG e in Rive
const liscio = (x, a = 0, b = 1) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * t * (t * (6 * t - 15) + 10); };
const uno = f => ((f % 1) + 1) % 1, onda1 = (f, d = 0) => Math.cos(2 * Math.PI * (f - d)), onda2 = (f, d = 0) => Math.cos(4 * Math.PI * (f - d));
const TALLONE = [-8, 12], PUNTA = [15, 12];                                    // nel piede, rispetto alla caviglia
function appoggio(f) {                                                          // f da 0 a D: caviglia e rotazione del piede, ricavate dal punto fermo a terra
  const gx = PS.S - VELO * f, su = liscio(f, .30, PS.D + .10), r = f < .16 ? -PS.tacco * (1 - liscio(f, -.04, .13)) : PS.punta * su, P = r < 0 ? TALLONE : PUNTA, q = giro(P[0], P[1], r);
  return [gx + P[0] - q[0], -q[1], r];
}
const DV = 1e-4, deriva = (f, v) => { const a = appoggio(f), b = appoggio(f + v * DV); return a.map((z, i) => (b[i] - z) / (v * DV)); };
function piedeA(fa) {                                                          // tutto il ciclo: in aria e' una curva che parte e arriva con la stessa velocita' dell'appoggio: nessuno scatto
  const f = uno(fa); if (f <= PS.D) return appoggio(f);
  const d = 1 - PS.D, w = (f - PS.D) / d, a = appoggio(PS.D), b = appoggio(0), va = deriva(PS.D, -1), vb = deriva(0, 1), w2 = w * w, w3 = w2 * w, h = [2 * w3 - 3 * w2 + 1, w3 - 2 * w2 + w, -2 * w3 + 3 * w2, w3 - w2];
  const p = a.map((z, i) => h[0] * z + h[1] * va[i] * d + h[2] * b[i] + h[3] * vb[i] * d); p[1] -= PS.H * Math.pow(Math.sin(Math.PI * Math.pow(w, .92)), 2); return p;
}
// il piede e' una forma sola: le dita restano a terra mentre il tallone sale (i punti davanti seguono l'osso della punta, con un peso graduale)
const PIEDE = [[-11, -9], [-15, 0], [-14, 11], [-8, 12], [2, 12.4], [12, 12.4], [20, 12], [29, 12], [30, 3], [24, -1], [17, -5], [10, -8], [7, -14]];
function piedeForma(r) {
  const b = r > 0 ? -Math.min(r, 38) * .92 : 0, q = PIEDE.map(([x, y]) => { const w = liscio(x, 7, 19), t = giro(x - 14, y - 11, b * w); return giro(14 + t[0], 11 + t[1], r); }), s = q.map(v => n1(v[0]) + "," + n1(v[1]));
  return [`M${s[0]} C${s[1]} ${s[2]} ${s[3]} C${s[4]} ${s[5]} ${s[6]} C${s[7]} ${s[8]} ${s[9]} C${s[10]} ${s[11]} ${s[12]} Z`, (x, y) => { const w = liscio(x, 7, 19), t = giro(x - 14, y - 11, b * w); return giro(14 + t[0], 11 + t[1], r); }];
}
// I puntini stanno su una griglia fissa attaccata all'osso (attacco -> punta): si spostano con l'arto e la loro misura non cambia mai, quindi non sfarfallano. gx = dove finisce l'ombra
function trama(p, gx, forza, passo = 4.7) {
  const [a, , c] = p, g = Math.atan2(c[1] - a[1], c[0] - a[0]) - Math.PI / 2, m = [(a[0] + c[0]) / 2, (a[1] + c[1]) / 2]; let s = "", r = 0;
  for (let y = -34; y <= 34; y += passo / 2, r++) for (let x = -24 + (r % 2) * passo / 2; x < gx; x += passo) { const q = forza * Math.min(1, (gx - x) / 13); if (q > .3) s += `M${n1(x - q)},${n1(y)}a${n1(q)},${n1(q)} 0 1 0 ${n1(2 * q)},0a${n1(q)},${n1(q)} 0 1 0 ${n1(-2 * q)},0`; }
  return TRAMA == "no" ? "" : `<path d="${s}" fill="${NERO}" transform="translate(${n1(m[0])},${n1(m[1])}) rotate(${n1(g * 180 / Math.PI)})"/>`;
}
// la sagoma dell'arto piu' i dischi lungo l'osso: dove la piega e' stretta il bordo si incrocia, e i dischi tengono la forma piena
function membro(p, w, n = 24) {
  let d = arto(p, w, n), q = d.slice(1, -2).split(" L").map(v => v.split(",").map(Number)), ar = 0; q.forEach((a, i) => { const b = q[(i + 1) % q.length]; ar += a[0] * b[1] - b[0] * a[1]; }); const v = ar > 0 ? 1 : 0;
  for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t, k = [0, 1].map(j => u * u * p[0][j] + 2 * u * t * p[1][j] + t * t * p[2][j]), r = (u * u * w[0] + 2 * u * t * w[1] + t * t * w[2]) / 2 - .05; d += ` M${n1(k[0] - r)},${n1(k[1])} a${n1(r)},${n1(r)} 0 1 ${v} ${n1(2 * r)},0 a${n1(r)},${n1(r)} 0 1 ${v} ${n1(-2 * r)},0 Z`; }
  return d;
}
const giu = (d, tr = "") => ({ d, tr });                                       // una sagoma: serve per l'alone, per il contorno e per il colore
const tratto = (L, col, sp) => L.map(q => `<path d="${q.d}" ${q.tr ? `transform="${q.tr}"` : ""} fill="${col}" stroke="${col}" stroke-width="${n1(2 * sp)}" stroke-linejoin="round" stroke-linecap="round"/>`).join("");
const pieno = (L, col) => L.map(q => `<path d="${q.d}" ${q.tr ? `transform="${q.tr}"` : ""} fill="${col}"/>`).join("");
const ritaglio = (L, dentro) => { const id = "k" + (++_id); return `<clipPath id="${id}">${L.map(q => `<path d="${q.d}" ${q.tr ? `transform="${q.tr}"` : ""}/>`).join("")}</clipPath><g clip-path="url(#${id})">${dentro}</g>`; };
// il guscio con l'arco da cui escono le gambe
const G_SU = "M-4,-66 C-36,-76 -66,-54 -70,-20 C-72,3 -66,20 -50,21 C-39,21.500 -35,9 -23,4 C-16,1.500 -10,1.500 -5,2 C-14,-14 -16,-42 -4,-66 Z", G_PA = "M-4,-66 C18,-66 33,-46 35,-22 C36,-8 32,5 22,6.500 C12,8 3,3 -5,2 C-14,-14 -16,-42 -4,-66 Z", G_ORLO = "M-4,-66 C-16,-42 -14,-14 -5,2 L1,13";
function gusciodentro() {
  return ritaglio([giu(G_SU)], `${ROSSO_S == ROSSO ? puntini(-78, -34, 0, 34, 5.4, (x, y) => Math.max(0, Math.min(2.35, 2.35 * (y + 30 - (x + 40) * .12) / 52)), NERO) : `<path d="M-80,-2 C-60,12 -30,8 0,2 L0,40 L-90,40 Z" fill="${ROSSO_S}"/>` + puntini(-78, -30, 0, 10, 5.6, (x, y) => Math.max(0, 2.6 * (y + 24) / 30), ROSSO_S)}<path d="M-56,-46 C-48,-58 -36,-64 -26,-64 C-36,-58 -44,-50 -50,-38 Z" fill="${LUCE}"/><g fill="none" stroke="${NERO}" stroke-width="4.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-30,-47 L-52,-37 L-54,-11 L-33,1 L-16,-10 L-15,-36 Z"/><path d="M-30,-47 L-24,-72 M-52,-37 L-74,-46 M-54,-11 L-74,0 M-33,1 L-38,30 M-16,-10 L-6,-6 M-15,-36 L-8,-40"/></g>`);
}
const piastra = () => ritaglio([giu(G_PA)], `<path d="M-20,-46 C4,-40 24,-42 40,-48 M-20,-22 C4,-14 24,-16 40,-22" fill="none" stroke="${NERO}" stroke-width="3.4"/>`);
// q: fase, moto (0 ferma .. 1 cammina), chiuso (occhi), bocca. Restituisce tutta la figura, alone compreso
function passo(q) {
  const f = q.fase || 0, m = q.moto ?? 1, P = PS, su = -P.molla * m * onda2(f, .085), an = [1.2 * m * onda1(f, .02), -P.bacino - su];      // y piu' alto = numero piu' piccolo: subito dopo il contatto il bacino scende
  const schia = 1 + .020 * m * -onda2(f, .10), piega = P.piega + 1.3 * m * onda2(f, .36), loc = (x, y) => { const r = giro(x / schia, y * schia, piega); return [an[0] + r[0], an[1] + r[1]]; };
  const fermo = [[5, -12, 0], [-6, -12, 0]], pz = (i, ff) => { const a = piedeA(ff), b = fermo[i]; return a.map((v, j) => b[j] + (v - b[j]) * m); };
  // gambe: dall'anca (sotto il guscio) alla caviglia. La lunghezza e' costante: quando la distanza cala, il ginocchio va avanti
  const gam = (i, ff, lato) => { const a = loc(-4 + lato * 3 * m * onda1(f, .02), 5), [x, y, r] = pz(i, ff), dx = x - a[0], dy = y - a[1], c = Math.hypot(dx, dy), h = 3 + .42 * Math.max(0, 47 - c), k = [(a[0] + x) / 2 + dy / c * h * 2 * .92, (a[1] + y) / 2 - dx / c * h * 2 * .92], p = [a, k, [x, y - 1]], w = [34, 28, 20], [fd, sk] = piedeForma(r); return { p, w, x, y, sk, L: [giu(membro(p, w)), giu(fd, `translate(${n1(x)},${n1(y)})`)] }; };
  const v = gam(0, f, 1), l = gam(1, f + .5, -1);
  const dita = g => { const t = (a, b, c) => { const q = [a, b, c].map(z => g.sk(...z)); return `M${n1(q[0][0])},${n1(q[0][1])} Q${n1(q[1][0])},${n1(q[1][1])} ${n1(q[2][0])},${n1(q[2][1])}`; }; return `<path d="${t([17.5, 11.5], [18.6, 8], [16.8, 5])} ${t([10, 11.5], [11, 8.4], [9.8, 6])}" transform="translate(${n1(g.x)},${n1(g.y)})" stroke="${NERO}" stroke-width="2.6" stroke-linecap="round" fill="none"/>`; };
  // braccia: la spalla sta sotto il mento; l'avambraccio arriva dopo
  const brac = (sx, sy, g0, d, w) => { const a = loc(sx, sy), g1 = g0 + 31 * m * onda1(f, d), g2 = g0 + 18 + 39 * m * onda1(f, d + .055), u = giro(0, 19, -g1), z = giro(0, 18, -g2), k = [a[0] + u[0], a[1] + u[1]], e = [k[0] + z[0], k[1] + z[1]], p = [a, [2 * k[0] - (a[0] + e[0]) / 2, 2 * k[1] - (a[1] + e[1]) / 2], e]; p[1] = [lerp((a[0] + e[0]) / 2, p[1][0], .8), lerp((a[1] + e[1]) / 2, p[1][1], .8)]; return { p, w, L: [giu(membro(p, w))] }; };
  const bv = brac(11 - 3 * m * onda1(f), -53, 15, .52, [24, 24, 21]), bl = brac(24 + 3 * m * onda1(f), -47, 15, .02, [23, 23, 20]);
  // coda, bacino, guscio, testa
  const cg = 4 * m * onda1(f, .16) + 3 * m * onda2(f, .16), co = [loc(-44, 10), loc(-64, 18 + cg * .4), loc(-80, 9 + cg)], coda = [giu(membro(co, [18, 13, 5]))];
  const bac = [giu("M-28,2 C-28,18 -14,21 -4,21 C8,21 19,17 19,2 C19,-10 -28,-10 -28,2 Z", `translate(${n1(an[0])},${n1(an[1])}) rotate(${n1(piega)}) scale(${n1(1 / schia)},${n1(schia)})`)];
  const tc = `translate(${n1(an[0])},${n1(an[1])}) rotate(${n1(piega)}) scale(${n1(1 / schia)},${n1(schia)})`, gr = 1.3 * m * onda2(f, .17), tg = `${tc} translate(0,${n1(.9 * m * onda2(f, .15))}) rotate(${n1(gr)} -8 -10)`;
  const gus = [giu(G_SU, tg)], pia = [giu(G_PA, tc)], nk = loc(17, -70), hy = -1.9 * m * onda2(f, .15) * -1, hg = 2 + 1.7 * m * onda2(f, .20) + .7 * m * onda1(f, .1), hs = 1 + .012 * m * -onda2(f, .16), tt = `translate(${n1(nk[0])},${n1(nk[1] + hy)}) rotate(${n1(hg)}) scale(${n1(1 / hs)},${n1(hs)})`;
  const te = [giu(TESTA, `${tt} scale(.166) translate(-520,-600)`)], A = SP + 2.9;
  let s = [coda, bl.L, l.L, bac, v.L, pia, gus, bv.L].map(L => tratto(L, ST.alone || CREMA, A)).join("") + tratto(te.map(z => ({ d: z.d, tr: z.tr })), ST.alone || CREMA, A / .166) + `<g transform="${tt}">${ciglia(q.chiuso || 0, ST.alone || CREMA, 2.9 / .166)}</g>`;      // l'alone e' la stessa sagoma, piu' larga: niente filtri
  const pezzo = (L, col, dentro = "") => tratto(L, NERO, SP) + pieno(L, col) + (dentro ? ritaglio(L, dentro) : "");
  s += pezzo(coda, PELLE) + pezzo(bl.L, OMBRA, trama(bl.p, 2, 1.9)) + pezzo(l.L, OMBRA, trama(l.p, 3, 2)) + dita(l) + pezzo(bac, NERO) + pezzo(v.L, PELLE, trama(v.p, 0, 2)) + dita(v);
  s += tratto(pia, NERO, SP) + tratto(gus, NERO, SP) + pieno(pia, SABBIA) + `<g transform="${tc}">${piastra()}</g>` + pieno(gus, ROSSO) + `<g transform="${tg}">${gusciodentro()}</g>` + ritaglio([...gus, ...pia, giu("M-22,-58 L10,-58 L10,3 L-18,3 Z", tc)], `<g transform="${tg}"><path d="${G_ORLO}" fill="none" stroke="${NERO}" stroke-width="14"/><path d="${G_ORLO}" fill="none" stroke="${CREMA}" stroke-width="6"/></g>`);
  s += pezzo(bv.L, PELLE, trama(bv.p, -1, 2)) + `<g transform="${tt}">${testa({ chiuso: q.chiuso || 0, bocca: q.bocca || 0 })}</g>`;
  return s;
}
if (typeof module !== "undefined") module.exports = { piedeA, piedeForma, PS, VELO, PIEDE };
