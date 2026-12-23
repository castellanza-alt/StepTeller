// T-044: Slo di profilo, tutta a forme (nessuna immagine). Origine sotto i piedi, y verso il basso, alta circa 190.
// Testa, guance e contorno vengono dall'icona B (T-043). Ogni pezzo ruota intorno al suo perno: si rifa' in Rive cosi' com'e'.
let NERO = "#090707", CREMA = "#FAE8C9", ROSSO = "#E61B10", ROSSO_S = "#B3130B", BLU = "#0A2C43", MEDIO = "#1D5171", SABBIA = "#F0CE93", PELLE = "#FDF0DB", OMBRA = "#E3C3A0", GIALLO = "#F4C53A", LUCE = "#FF8A78", TRAMA = "punti";    // si cambiano strato per strato con tinta() (stampa.js)
const TESTA = "M158.1,467.6 C158.3,434.6 167.2,382.2 184.3,342.7 C201.3,303.3 228.0,261.3 260.2,230.8 C292.4,200.4 334.0,176.2 377.6,159.9 C421.3,143.5 473.1,133.8 522.1,132.7 C571.0,131.7 624.3,139.0 671.1,153.4 C717.8,167.9 765.0,191.7 802.7,219.7 C840.3,247.6 873.1,284.0 896.9,321.3 C920.7,358.6 938.0,402.0 945.4,443.5 C952.8,484.9 951.4,531.3 941.3,569.9 C931.2,608.5 910.5,648.0 884.8,675.2 C859.2,702.5 824.5,722.2 787.3,733.4 C750.1,744.5 705.9,745.7 661.6,742.0 C617.2,738.2 567.8,724.1 521.2,710.8 C474.6,697.5 425.7,679.4 382.1,662.2 C338.4,645.1 292.3,628.0 259.2,607.7 C226.0,587.5 199.9,564.0 183.1,540.6 C166.2,517.3 157.9,500.6 158.1,467.6 Z";
const n1 = v => Math.round(v * 10) / 10, SP = 6.4;
let _id = 0;
function puntini(x0, y0, x1, y1, passo, r, col = NERO) {           // r(x,y) = raggio
  let s = ""; let i = 0;
  if (TRAMA == "no") return "";
  if (TRAMA == "tratti") { let d = {}; for (let y = y0; y <= y1; y += passo / 2, i++) for (let x = x0 + (i % 2) * passo / 2; x <= x1; x += passo) { const q = r(x, y); if (q > passo * .05) { const k = Math.min(9, Math.ceil(q / passo * 14)); (d[k] = d[k] || []).push(`M${n1(x - passo * .5)},${n1(y + passo * .5)}L${n1(x + passo * .5)},${n1(y - passo * .5)}`); } } return Object.keys(d).map(k => `<path d="${d[k].join("")}" stroke="${col}" stroke-width="${n1(k * passo / 14 * 1.1)}" fill="none"/>`).join(""); }
  if (TRAMA == "spray") { const g = k => { const v = Math.sin(k * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); }; let k = 0; for (let y = y0; y <= y1; y += passo * .36) for (let x = x0; x <= x1; x += passo * .36) { k++; const q = r(x, y); if (q > 0 && g(k) < q / passo * 1.9) { const a = x + (g(k + .3) - .5) * passo * .5, b = y + (g(k + .7) - .5) * passo * .5, c = passo * (.09 + .10 * g(k + .1)); s += `M${n1(a - c)},${n1(b)}h${n1(2 * c)}v${n1(2 * c)}h${n1(-2 * c)}Z`; } } return `<path d="${s}" fill="${col}"/>`; }
  for (let y = y0; y <= y1; y += passo / 2, i++) for (let x = x0 + (i % 2) * passo / 2; x <= x1; x += passo) { const q = r(x, y); if (q > passo * .05) s += `M${n1(x - q)},${n1(y)}a${n1(q)},${n1(q)} 0 1 0 ${n1(2 * q)},0a${n1(q)},${n1(q)} 0 1 0 ${n1(-2 * q)},0`; }
  return `<path d="${s}" fill="${col}"/>`;
}
function arto(p, w, n = 14) {                                        // p: 3 punti (curva), w: larghezze ai tre punti -> contorno chiuso
  const [a, b, c] = p, S = [], D = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, u = 1 - t, x = u * u * a[0] + 2 * u * t * b[0] + t * t * c[0], y = u * u * a[1] + 2 * u * t * b[1] + t * t * c[1];
    let dx = 2 * u * (b[0] - a[0]) + 2 * t * (c[0] - b[0]), dy = 2 * u * (b[1] - a[1]) + 2 * t * (c[1] - b[1]); const l = Math.hypot(dx, dy) || 1; dx /= l; dy /= l;
    const r = (u * u * w[0] + 2 * u * t * w[1] + t * t * w[2]) / 2; S.push([x - dy * r, y + dx * r]); D.push([x + dy * r, y - dx * r]);
    if (i == n) { const g = Math.atan2(dy, dx); for (let k = 1; k < 8; k++) S.push([x + r * Math.cos(g + Math.PI / 2 - k * Math.PI / 8), y + r * Math.sin(g + Math.PI / 2 - k * Math.PI / 8)]); }
  }
  const g0 = Math.atan2(b[1] - a[1], b[0] - a[0]), r0 = w[0] / 2, T = []; for (let k = 1; k < 8; k++) T.push([a[0] + r0 * Math.cos(g0 - Math.PI / 2 - k * Math.PI / 8), a[1] + r0 * Math.sin(g0 - Math.PI / 2 - k * Math.PI / 8)]);
  return "M" + S.concat(D.reverse(), T).map(q => n1(q[0]) + "," + n1(q[1])).join(" L") + " Z";
}
function gruppo(ds, col, dentro = "") {                              // contorno unico, poi i colori, poi quello che sta dentro
  const id = "g" + (++_id); return ds.map(d => `<path d="${d}" fill="${NERO}" stroke="${NERO}" stroke-width="${2 * SP}" stroke-linejoin="round"/>`).join("") + ds.map(d => `<path d="${d}" fill="${col}"/>`).join("") + (dentro ? `<clipPath id="${id}">${ds.map(d => `<path d="${d}"/>`).join("")}</clipPath><g clip-path="url(#${id})">${dentro}</g>` : "");
}
const ruota = (x, y, g) => { const a = g * Math.PI / 180; return [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]; };
function piede(ax, ay, g, col, dita = 1) {                            // il piede: caviglia in (ax, ay), g = punta su
  const d = "M-11,-9 C-15,0 -14,11 -8,12 L20,12 C29,12 30,3 24,-1 C17,-5 10,-8 7,-14 Z"; return { d, t: `translate(${n1(ax)},${n1(ay)}) rotate(${n1(-g)})`, col, dita };
}
function gamba(fa, anca, S, H, lontana) {                             // fa: 0..1; mezza appoggiata, mezza in aria
  let x, y, g; const f = ((fa % 1) + 1) % 1;
  if (f < .5) { const u = f / .5; x = S * (1 - 2 * u); y = 0; g = u < .2 ? 22 * (1 - u / .2) : u > .68 ? -46 * ((u - .68) / .32) : 0; if (g < 0) y = g * .16; }
  else { const u = (f - .5) / .5, e = u * u * (3 - 2 * u); x = S * (-1 + 2 * e); y = -H * Math.sin(Math.PI * Math.min(1, u * 1.08)) - 7 * (1 - u) * (1 - u); g = -46 + 68 * Math.min(1, u * 1.35); }
  const cav = [x - 4, y - 14], gin = [(anca[0] + cav[0]) / 2 + 9 + Math.max(0, x) * .10, (anca[1] + cav[1]) / 2 - 3];
  const c = lontana ? OMBRA : PELLE, l = arto([anca, gin, cav], [30, 25, 20]), p = piede(cav[0], cav[1] + 2, g, c);
  const id = "g" + (++_id);
  return `<path d="${l}" fill="${NERO}" stroke="${NERO}" stroke-width="${2 * SP}" stroke-linejoin="round"/><path d="${p.d}" transform="${p.t}" fill="${NERO}" stroke="${NERO}" stroke-width="${2 * SP}" stroke-linejoin="round"/>` +
    `<path d="${l}" fill="${c}"/><path d="${p.d}" transform="${p.t}" fill="${c}"/><clipPath id="${id}"><path d="${l}"/></clipPath><g clip-path="url(#${id})">${puntini(anca[0] - 60, -60, anca[0] + 40, 0, 5.4, (a, b) => { const m = (b - anca[1]) / (cav[1] - anca[1]), ax = anca[0] + (cav[0] - anca[0]) * m; return Math.max(0, 2.3 * (1 - (a - ax + 15) / (lontana ? 24 : 15))); })}</g>` +
    `<g transform="${p.t}" stroke="${NERO}" stroke-width="2.6" stroke-linecap="round" fill="none"><path d="M17,12 C18,9 18,7 16.5,5 M9.5,12 C10.5,9.5 10.5,8 9.5,6.5"/></g>`;
}
function braccio(sp, g, lontano, piega = 16) {                         // g: gradi dalla verticale, avanti positivo
  const b = ruota(piega * .5, 17, -g), m = ruota(piega, 34, -g), c = lontano ? OMBRA : PELLE, d = arto([sp, [sp[0] + b[0] - piega * .35, sp[1] + b[1]], [sp[0] + m[0], sp[1] + m[1]]], [23, 23, 20]);
  return gruppo([d], c, puntini(sp[0] - 45, sp[1] - 20, sp[0] + 45, sp[1] + 45, 5.4, (x, y) => { const u = ruota(x - sp[0], y - sp[1], g); return Math.max(0, 2.2 * (1 - (u[0] + 12) / (lontano ? 20 : 12))); }));
}
function occhio(cx, cy, rx, ry, dx, chiuso) {
  if (chiuso > .6) return `<path d="M${cx - rx},${cy + 6} Q${cx},${cy + ry * .55} ${cx + rx},${cy + 2}" fill="none" stroke="${NERO}" stroke-width="26" stroke-linecap="round"/>`;
  const k = 1 - chiuso * .85; return `<g transform="translate(${cx},${cy}) scale(1,${k})"><ellipse rx="${rx}" ry="${ry}" fill="#fff" stroke="${NERO}" stroke-width="15"/><ellipse cx="${dx}" cy="3" rx="${rx * .84}" ry="${ry * .88}" fill="${NERO}"/><ellipse cx="${dx - rx * .20}" cy="${-ry * .40}" rx="${rx * .34}" ry="${ry * .29}" fill="#fff"/><ellipse cx="${dx + rx * .34}" cy="${ry * .40}" rx="${rx * .16}" ry="${ry * .13}" fill="#fff"/></g>`;
}
function testa(q) {
  const id = "g" + (++_id), c = q.chiuso || 0, b = q.bocca || 0;
  const ciglia = c > .6 ? "" : `<g stroke="${NERO}" stroke-width="19" stroke-linecap="round" fill="none"><path d="M534,326 C506,316 486,298 474,270"/><path d="M516,376 C486,374 462,362 444,340"/><path d="M568,294 C548,280 536,262 530,236"/></g><g stroke="${NERO}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M900,330 C922,322 940,308 950,288"/><path d="M910,366 C934,364 954,354 968,338"/></g>`;
  const bocca = b < .15 ? `<path d="M742,598 C756,632 806,634 824,596" fill="none" stroke="${NERO}" stroke-width="17" stroke-linecap="round"/>` : `<path d="M730,592 Q786,612 838,588 Q838,${600 + 78 * b} 786,${600 + 84 * b} Q738,${604 + 74 * b} 730,592 Z" fill="${NERO}" stroke="${NERO}" stroke-width="15" stroke-linejoin="round"/><ellipse cx="787" cy="${600 + 68 * b}" rx="${30}" ry="${20 * b}" fill="${ROSSO}"/>`;
  return `<g transform="scale(.166) translate(-520,-600)"><path d="${TESTA}" fill="${NERO}" stroke="${NERO}" stroke-width="${2 * SP / .166}" stroke-linejoin="round"/><path d="${TESTA}" fill="${PELLE}"/><clipPath id="${id}"><path d="${TESTA}"/></clipPath><g clip-path="url(#${id})">` +
    `<path d="M120,470 C200,600 420,650 640,690 C760,712 880,690 960,560 L980,800 L100,800 Z" fill="${OMBRA}"/>` + puntini(150, 200, 520, 720, 31, (x, y) => Math.max(0, 14.5 * (1 - (x - 150 - Math.max(0, y - 420) * .55 - Math.max(0, 330 - y) * .5) / 190))) +
    `<ellipse cx="462" cy="548" rx="66" ry="40" fill="${ROSSO}" transform="rotate(6 462 548)"/><ellipse cx="930" cy="540" rx="40" ry="38" fill="${ROSSO}"/><path d="M640,176 C740,196 830,262 868,340 C846,336 800,310 760,272 C720,236 660,206 640,176 Z" fill="#fff"/></g>` +
    ciglia + occhio(618, 418, 98, 128, 9, c) + occhio(864, 412, 56, 112, 6, c) + bocca + `</g>`;
}
function corpo() {
  const g = "M-4,-66 C-36,-76 -66,-54 -70,-20 C-73,10 -54,28 -22,26 C-14,25 -8,22 -3,20 C-15,-6 -17,-40 -4,-66 Z", p = "M-4,-66 C18,-66 33,-46 35,-22 C37,4 24,22 -3,20 C-14,-6 -17,-40 -4,-66 Z", id = "g" + (++_id), i2 = "g" + (++_id);
  return `<path d="${g}" fill="${NERO}" stroke="${NERO}" stroke-width="${2 * SP}" stroke-linejoin="round"/><path d="${p}" fill="${NERO}" stroke="${NERO}" stroke-width="${2 * SP}" stroke-linejoin="round"/><path d="${g}" fill="${ROSSO}"/><clipPath id="${id}"><path d="${g}"/></clipPath><g clip-path="url(#${id})"><path d="M-80,-2 C-60,12 -30,14 0,6 L0,40 L-90,40 Z" fill="${ROSSO_S}"/>${puntini(-78, -30, 0, 10, 5.6, (x, y) => Math.max(0, 2.6 * (y + 24) / 30), ROSSO_S)}` +
    `<path d="M-56,-46 C-48,-58 -36,-64 -26,-64 C-36,-58 -44,-50 -50,-38 Z" fill="${LUCE}"/><g fill="none" stroke="${NERO}" stroke-width="4.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-30,-47 L-52,-37 L-54,-11 L-33,1 L-16,-10 L-15,-36 Z"/><path d="M-30,-47 L-24,-72 M-52,-37 L-74,-46 M-54,-11 L-74,0 M-33,1 L-36,30 M-16,-10 L-6,-6 M-15,-36 L-8,-40"/></g>${typeof ST != "undefined" && ST.guscio ? ST.guscio() : ""}</g>` +
    `<path d="${p}" fill="${SABBIA}"/><clipPath id="${i2}"><path d="${p}"/></clipPath><g clip-path="url(#${i2})"><path d="M-20,-46 C4,-40 24,-42 40,-48 M-20,-22 C4,-14 24,-16 40,-22 M-20,2 C4,8 24,6 40,0" fill="none" stroke="${NERO}" stroke-width="3.4"/></g><path d="M-4,-66 C-17,-40 -14,-6 -3,20" fill="none" stroke="${NERO}" stroke-width="14"/><path d="M-4,-66 C-17,-40 -14,-6 -3,20" fill="none" stroke="${CREMA}" stroke-width="6"/>`;
}
// q: fase (0..1, un ciclo = due passi), piega (gradi in avanti), S (mezzo passo), H (alzata del piede), su (rimbalzo), chiuso, bocca, slancio
function slo(q) {
  const f = q.fase || 0, S = q.S ?? 24, H = q.H ?? 15, piega = q.piega ?? 14, m = q.moto ?? 1, su = (q.su ?? 3.2) * m * (.5 - .5 * Math.cos(4 * Math.PI * (f + .10))) + (q.alto || 0), anca = [0, -45 - su], sv = Math.cos(2 * Math.PI * f);
  const loc = (x, y) => { const r = ruota(x, y, piega); return [anca[0] + r[0], anca[1] + r[1]]; }, sp = loc(14, -46), sl = loc(26, -44), co = loc(12, -74);
  const gA = (q.braccia ?? 46) * m; let s = "";
  s += gruppo([arto([loc(-46, 14), loc(-66, 20), loc(-80, 10 + 4 * sv)], [17, 13, 4])], PELLE);
  s += braccio(sl, 18 + gA * sv, 1);
  s += gamba(f + .5, loc(4, 10), S * m, H * m, 1);
  s += `<g transform="translate(${n1(anca[0])},${n1(anca[1])}) rotate(${n1(piega + 1.5 * sv * m)})">${corpo()}</g>`;
  s += gamba(f, loc(-2, 9), S * m, H * m, 0);
  s += braccio(sp, 14 - gA * sv, 0);
  s += `<g transform="translate(${n1(co[0] + 6)},${n1(co[1] + 4 + (q.ritardo ?? 1.6) * m * Math.cos(4 * Math.PI * (f - .06)))}) rotate(${n1((q.testa ?? 2) + 1.6 * m * Math.sin(4 * Math.PI * f))})">${testa(q)}</g>`;
  return s;
}
if (typeof module !== "undefined") module.exports = { slo };
