// T-044: la Home in stile stampa. Vale la A (D-068): strada e mondo a 0 gradi, tutto scorre solo in orizzontale. B e C, inclinate, sono chiuse e restano per confronto. Punti, 393 x 852.
// Tre strati separati: 1) il mondo a piani (immagini ritagliate + forme), 2) Slo (forme, da rifare in Rive), 3) i comandi (forme e testo vero).
const P = "file:///Volumes/SSD/Temp/NEAT/t044/pezzi/", W = 393, H = 852, rad = g => g * Math.PI / 180, tan = g => Math.tan(rad(g)), $ = i => document.getElementById(i);
const lerp = (a, b, t) => a + (b - a) * t, lim = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), dolce = t => { t = lim(t); return t * t * (3 - 2 * t); }, molla = t => t <= 0 ? 0 : 1 - Math.exp(-6 * t) * Math.cos(11 * t);
const sorte = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const mil = n => String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g, "."), OB = 8500;
const CFG = {
  A: { ang: 0, orlo: 606, strada: 28, slo: [108, .92], posa: { S: 27, H: 15, piega: 13 }, medio: 1, tempio: .80, sk: [0, 0, 0, 0], sole: [262, 222, 86], monte: [-190, 216, 1], num: 108, vento: .8 },
  B: { ang: -11, orlo: 684, strada: 32, slo: [126, 1.1], posa: { S: 36, H: 22, piega: 22, testa: -3, braccia: 60 }, medio: 1.12, tempio: .82, sk: [-2, -6, -9.5, -11], sole: [292, 226, 92], monte: [-160, 206, 1], num: 120, vento: 1 },
  C: { ang: -17, orlo: 728, strada: 34, slo: [138, 1.34], posa: { S: 48, H: 32, piega: 31, testa: -8, braccia: 82, alto: 10 }, medio: 1.2, tempio: .8, sk: [-3, -9, -14, -17], sole: [300, 292, 104], monte: [-6, 330, .74], num: 126, vento: 1.8 },
};
let V, C, QN = {}, ST = {};                                                              // ST: lo stile (stili.js). Vuoto = la stampa di sempre
const BASE = { NERO, CREMA, ROSSO, ROSSO_S, BLU, MEDIO, SABBIA, PELLE, OMBRA, GIALLO, LUCE, BIANCO, TRAMA, CIFRE: "#C01509" }; let CIFRE = BASE.CIFRE;
const tinta = dove => { ({ NERO, CREMA, ROSSO, ROSSO_S, BLU, MEDIO, SABBIA, PELLE, OMBRA, GIALLO, LUCE, BIANCO, TRAMA, CIFRE } = Object.assign({}, BASE, ST.tinte, (ST.per || {})[dove])); return ""; };
// ---- pezzi disegnati ------------------------------------------------------------------------------------------------
const FOGLIA = (() => { let p = [[.035, .95], [.05, .30]]; for (const [a, l, w] of [[38, .52, .13], [-6, .84, .17], [-48, .95, .18], [-90, 1.08, .19]]) { const c = Math.cos(rad(a)), s = Math.sin(rad(a)), q = (u, v) => [u * c - v * s, u * s + v * c]; const giro = a == -90 ? [q(l * .34, w * .62), q(l * .60, w * 1.1), q(l * .66, w * .55), q(l, 0)] : [q(l * .30, w * .55), q(l * .58, w * 1.1), q(l * .65, w * .55), q(l, 0), q(l * .65, -w * .55), q(l * .58, -w * 1.1), q(l * .30, -w * .55)]; p = p.concat(giro); } const sp = p.slice(0, -1).reverse().map(([x, y]) => [-x, y]); return "M" + p.concat(sp).map(v => v.map(z => z.toFixed(3)).join(",")).join(" L") + " Z"; })();
function foglia(x, y, r, g, sch = 1, sp = 2.4, col = ROSSO) { return `<g transform="translate(${n1(x)},${n1(y)}) rotate(${n1(g)}) scale(${n1(r * 10) / 10},${n1(r * sch * 10) / 10})"><path d="${FOGLIA}" fill="${col}" stroke="${NERO}" stroke-width="${sp / r}" stroke-linejoin="round" /><path d="M0,.2 L0,-.82 M0,.05 L.48,-.52 M0,.05 L-.48,-.52 M0,.12 L.62,.05 M0,.12 L-.62,.05" stroke="${ROSSO_S}" stroke-width="${1.5 / r}" fill="none"/></g>`; }
const scheggia = (x, y, l, s, col, g = 0) => `<path d="M${n1(x)},${n1(y)} l${n1(l * .3)},${n1(-s / 2)} L${n1(x + l)},${n1(y)} l${n1(-l * .55)},${n1(s / 2)} Z" fill="${col}" ${g ? `transform="rotate(${g} ${x} ${y})"` : ""}/>`;
function pennello(x, y, l, h, g, seme, col = ROSSO, n = 16) { const r = sorte(seme); let s = ""; for (let i = 0; i < n; i++) { const v = (i + r() * .8) / n, a = r() * l * .32, b = l * (.55 + .45 * r()), sp = h / n * (.7 + 1.1 * r()); s += `<path d="M${n1(a)},${n1(v * h)} Q${n1((a + b) / 2)},${n1(v * h - sp)} ${n1(b)},${n1(v * h + 1)} Q${n1((a + b) / 2)},${n1(v * h + sp)} ${n1(a)},${n1(v * h)} Z"/>`; } return `<g transform="translate(${x},${y}) rotate(${g})" fill="${col}">${s}</g>`; }
function nuvola(x, y, k, seme) {
  const r = sorte(seme), c = []; let n = 7; for (let i = 0; i < n; i++) { const u = i / (n - 1), h = Math.sin(Math.PI * (.15 + .8 * u)); c.push([u * 150, -h * 24 * (.7 + .6 * r()), 14 + 16 * h * (.7 + .5 * r())]); }
  let s = c.map(q => `<circle cx="${n1(q[0])}" cy="${n1(q[1])}" r="${n1(q[2] + 2.6)}" fill="${BLU}"/>`).join("") + `<path d="M-13,8 Q0,-6 30,-8 H130 Q160,-4 200,9 Q90,24 -13,8 Z" fill="${BLU}"/>` + c.map(q => `<circle cx="${n1(q[0])}" cy="${n1(q[1])}" r="${n1(q[2])}" fill="${CREMA}"/>`).join("") + `<path d="M-14,5.6 Q4,-4 30,-10 H130 Q156,-1 186,8.4 Q90,20 -14,5.6 Z" fill="${CREMA}"/>`;
  s += c.map((q, i) => i % 2 ? `<path d="M${n1(q[0] - q[2] * .62)},${n1(q[1] + q[2] * .1)} a${n1(q[2] * .66)},${n1(q[2] * .66)} 0 0 1 ${n1(q[2] * 1.05)},${n1(-q[2] * .42)}" fill="none" stroke="${BLU}" stroke-width="2"/>` : "").join("") + `<path d="M20,0 Q70,-6 120,2 M52,7 Q90,3 150,8" fill="none" stroke="${BLU}" stroke-width="1.7" stroke-linecap="round"/>`;
  return `<g transform="translate(${x},${y}) scale(${k})">${s}</g>`;
}
// l'onda: due curve (dorso e incavo) e le strisce in mezzo; la schiuma sono cerchi e artigli lungo la cresta
const bez = (p, t) => { const n = (p.length - 1) / 3, i = Math.min(n - 1, Math.floor(t * n)), u = t * n - i, [a, b, c, d] = p.slice(i * 3, i * 3 + 4), v = 1 - u; return [0, 1].map(k => v * v * v * a[k] + 3 * v * v * u * b[k] + 3 * v * u * u * c[k] + u * u * u * d[k]); };
const DORSO = [[-150, 330], [-60, 270], [-20, 120], [70, 48], [130, 0], [230, -8], [282, 48], [306, 74], [312, 108], [296, 138]], INCAVO = [[250, 330], [190, 310], [140, 262], [142, 200], [144, 140], [196, 96], [240, 100], [266, 102], [286, 118], [296, 138]];
const filo = (f, a = 0, b = 1, n = 40) => Array.from({ length: n + 1 }, (_, i) => f(a + (b - a) * i / n)), linea = p => "M" + p.map(q => n1(q[0]) + "," + n1(q[1])).join(" L");
function onda(x, y, k, g = 0, fase = 0, specchio = 1) {
  const o = t => bez(DORSO, t), i = t => bez(INCAVO, t), m = v => t => { const a = o(t), b = i(t); return [lerp(a[0], b[0], v), lerp(a[1], b[1], v)]; }, r = sorte(5);
  const banda = (a, b, col) => `<path d="${linea(filo(m(a)).concat(filo(m(b)).reverse()))} Z" fill="${col}"/>`;
  let s = `<path d="${linea(filo(o).concat(filo(i).reverse()))} Z" fill="${BLU}" stroke="${NERO}" stroke-width="9" stroke-linejoin="round"/>` + banda(0, 1, BLU) + banda(.10, .20, MEDIO) + banda(.30, .36, CREMA) + banda(.42, .56, MEDIO) + banda(.64, .69, CREMA) + banda(.76, .86, MEDIO);
  s += `<path d="${linea(filo(m(.25)))} ${linea(filo(m(.49), 0, .9))} ${linea(filo(m(.92)))}" fill="none" stroke="${NERO}" stroke-width="2.2"/>`;
  const nero = [], bianco = []; const cer = (q, rr) => { nero.push(`<circle cx="${n1(q[0])}" cy="${n1(q[1])}" r="${n1(rr + 4)}"/>`); bianco.push(`<circle cx="${n1(q[0])}" cy="${n1(q[1])}" r="${n1(rr)}"/>`); };
  const artiglio = (q, l, a) => { const d = `M${n1(q[0] - 6 * Math.sin(a))},${n1(q[1] + 6 * Math.cos(a))} Q${n1(q[0] + l * .7 * Math.cos(a - .5))},${n1(q[1] + l * .7 * Math.sin(a - .5))} ${n1(q[0] + l * Math.cos(a + .45))},${n1(q[1] + l * Math.sin(a + .45))} Q${n1(q[0] + l * .45 * Math.cos(a + .2))},${n1(q[1] + l * .45 * Math.sin(a + .2))} ${n1(q[0] + 6 * Math.sin(a))},${n1(q[1] - 6 * Math.cos(a))} Z`; nero.push(`<path d="${d}" stroke="${NERO}" stroke-width="8" stroke-linejoin="round"/>`); bianco.push(`<path d="${d}"/>`); };
  for (let j = 0; j <= 26; j++) { const t = .40 + .60 * j / 26, q = o(t), c = 1 + .12 * Math.sin(2 * Math.PI * (fase + j * .21)); cer([q[0], q[1] + 5], (6 + 9 * r()) * c * (t > .93 ? .7 : 1)); if (j > 8 && j % 2) { const e = o(Math.min(1, t + .01)), a = Math.atan2(e[1] - q[1], e[0] - q[0]); artiglio([q[0] + 3, q[1] + 6], (22 + 16 * r()) * c, a + .15); } }
  for (let j = 0; j <= 5; j++) { const t = .60 + .38 * j / 5, q = i(t), c = 1 + .12 * Math.sin(2 * Math.PI * (fase + j * .3)); artiglio([q[0], q[1] - 3], (30 + 14 * r()) * c, 1.0 + .35 * (1 - j / 5)); cer([q[0], q[1] - 6], 9 + 4 * r()); }
  s += `<g fill="${NERO}">${nero.join("")}</g><g fill="${CREMA}">${bianco.join("")}</g>`;
  for (let j = 0; j < 26; j++) { const a = r(), b = r(), z = (fase * (.6 + r()) + r()) % 1; s += `<circle cx="${n1(200 + 190 * a + 30 * z)}" cy="${n1(-30 + 150 * b * b + 60 * z * z)}" r="${n1(1.4 + 3.4 * r() * (1 - z * .5))}" fill="${CREMA}" stroke="${NERO}" stroke-width="1.6"/>`; }
  return `<g transform="translate(${n1(x)},${n1(y)}) rotate(${n1(g)}) scale(${k * specchio},${k})">${s}</g>`;
}
function flutti(y, amp, seme, fase, dx = 0) {                                 // le onde piccole in fondo al pannello
  let s = ""; const r = sorte(seme);
  for (let j = 0; j < 3; j++) { const b = y + j * 17, f = x => b - amp * (1 - j * .22) * Math.pow(Math.abs(Math.sin((x + dx) / 58 + j * 1.3 + fase)), .8); const l = d => linea(filo(t => { const x = -10 + t * 420; return [x, f(x) + d]; }, 0, 1, 90));
    s += `<path d="${l(0)} L410,900 L-10,900 Z" fill="${j % 2 ? MEDIO : BLU}" stroke="${CREMA}" stroke-width="6"/><path d="${l(0)}" fill="none" stroke="${NERO}" stroke-width="2.6"/><path d="${l(7)}" fill="none" stroke="${CREMA}" stroke-width="2.6"/><path d="${l(12)}" fill="none" stroke="${CREMA}" stroke-width="1.2"/>`; }
  return s;
}
const ciuffo = (x, y, k, col, n = 7) => { let s = ""; for (let i = 0; i < n; i++) { const a = -90 + (i - (n - 1) / 2) * (150 / n), l = 28 * (1 - Math.abs(i - (n - 1) / 2) * .10); s += `<path d="M-3,0 Q${n1(l * .5 * Math.cos(rad(a)) - 3)},${n1(l * .62 * Math.sin(rad(a)))} ${n1(l * Math.cos(rad(a)))},${n1(l * Math.sin(rad(a)))} Q${n1(l * .5 * Math.cos(rad(a)) + 5)},${n1(l * .5 * Math.sin(rad(a)))} 4,0 Z"/>`; } return `<g transform="translate(${n1(x)},${n1(y)}) scale(${k})" fill="${col}" stroke="${NERO}" stroke-width="2.4" stroke-linejoin="round">${s}</g>`; };
// ---- la strada di pietra, i ciuffi e cio' che passa davanti ---------------------------------------------------------------
function selciato(s) {
  const h = C.strada; let g = `<rect x="-60" y="0" width="560" height="${h + 26}" fill="${BLU}"/><rect x="-60" y="0" width="560" height="17" fill="${CREMA}"/><rect x="-60" y="17" width="560" height="9" fill="${SABBIA}"/>`, d = "", p = "";
  for (let i = Math.floor((s - 60) / 44); i < (s + 470) / 44; i++) { const r = sorte(i * 77 + 5), x = i * 44 - s + r() * 12; d += `M${n1(x + 7)},0 L${n1(x)},17 M${n1(x)},17 V26 `; if (r() > .6) d += `M${n1(x + 14)},${n1(8 + r() * 3)} l${n1(5 + 5 * r())},1.6 `; p += `<circle cx="${n1(x + 22 + r() * 9)}" cy="${n1(4 + r() * 8)}" r="1"/><circle cx="${n1(x + 30)}" cy="${n1(12 + r() * 3)}" r=".8"/>`; }
  let m = ""; for (let i = Math.floor((s - 60) / 30); i < (s + 470) / 30; i++) { const r = sorte(i * 31 + 9), x = i * 30 - s; m += `<path d="M${n1(x + 2)},30 h${n1(20 + 6 * r())} l3,${n1(9 + 4 * r())} l-4,6 h-22 l-3,-8 Z"/>`; }
  return g + `<g fill="${MEDIO}">${m}</g><path d="${d}" stroke="${NERO}" stroke-width="1.8" fill="none" stroke-linecap="round"/><g fill="${NERO}">${p}</g><path d="M-60,0 H500 M-60,26 H500" stroke="${NERO}" stroke-width="4.4"/>`;
}
function ciuffi(s) { let g = ""; for (let i = Math.floor((s - 80) / 96); i < (s + 480) / 96; i++) { const r = sorte(i * 13 + 3), x = i * 96 - s + r() * 40, k = 1.05 + .75 * r(); g += ciuffo(x + 22 * k, C.strada + 24, k * .72, r() < .5 ? CREMA : SABBIA, 7) + ciuffo(x, C.strada + 25, k, i % 2 ? ROSSO : MEDIO, 9); } return g; }
// ---- comandi -----------------------------------------------------------------------------------------------------------
const cv = document.createElement("canvas").getContext("2d"), largo = (t, c) => { cv.font = `${c}px AN`; return cv.measureText(t).width; };
const testo = (x, y, t, c, col, altro = "") => `<text x="${n1(x)}" y="${n1(y)}" font-family="AN" font-size="${c}" fill="${col}" ${altro}>${t}</text>`;
const stella = (x, y, r, col = GIALLO, sp = 2) => `<path d="M${Array.from({ length: 10 }, (_, i) => { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .5 : r; return n1(x + q * Math.cos(a)) + "," + n1(y + q * Math.sin(a)); }).join(" L")} Z" fill="${col}" ${sp ? `stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round"` : ""}/>`;
function targa(x, y, w, h, col, dentro, sp = 3.4, om = [4, 5], ombra = NERO) { if (ST.targa) return ST.targa(x, y, w, h, col, dentro, sp, om, ombra); const d = `M${n1(x + h * .22)},${y} H${n1(x + w + h * .22)} L${n1(x + w)},${y + h} H${x} Z`; return `<path d="${d}" fill="${ombra}" stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round" transform="translate(${om})"/><path d="${d}" fill="${col}" stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round"/>` + dentro; }
// partenza e arrivo: il letto e il traguardo. Piede in (0, 0). In mezzo niente figure, solo tacche ai quarti
function letto() {
  const p = (d, c, s = 2.8) => `<path d="${d}" fill="${c}" stroke="${NERO}" stroke-width="${s}" stroke-linejoin="round"/>`;
  return `<path d="M-20,0 V-8 M24,0 V-8" stroke="${NERO}" stroke-width="5.5" stroke-linecap="square"/>` + p("M-24,-31 Q-20.500,-34 -17,-31 V-3 H-24 Z", ROSSO) + p("M22,-19 H27.500 V-3 H22 Z", ROSSO) + p("M-17,-13 H22 V-5 H-17 Z", CREMA) + p("M-16,-14 Q-18,-24 -11,-24 H-4 Q1,-24 0,-14 Z", PELLE, 2.6) + p("M-3,-6 V-14 Q0,-23 9,-22 Q20,-22 22,-16 V-6 Z", BLU) + `<path d="M-3,-14 Q5,-11.500 5,-6" stroke="${CREMA}" stroke-width="2.2" fill="none"/>`;
}
function traguardo(w, h, fase = 0) {
  const f = h * .46, c = 6, n = 3, a = w / c, b = f / n, o = i => Math.sin(i * 1.05 - fase * 6.283) * h * .012; let q = "";
  for (let i = 0; i < c; i++) for (let j = 0; j < n; j++) if ((i + j) % 2 == 0) q += `M${n1(-w / 2 + i * a)},${n1(-h + j * b + o(i))} l${n1(a)},${n1(o(i + 1) - o(i))} v${n1(b)} l${n1(-a)},${n1(o(i) - o(i + 1))} Z `;
  const l = linea(Array.from({ length: c + 1 }, (_, i) => [-w / 2 + i * a, -h + o(i)]).concat(Array.from({ length: c + 1 }, (_, i) => [w / 2 - i * a, -h + f + o(c - i)]))) + " Z", pali = `M${-w / 2},0 V${-h - 4} M${w / 2},0 V${-h - 4}`;
  return `<path d="${pali}" stroke="${NERO}" stroke-width="6" stroke-linecap="square"/><path d="${l}" fill="${CREMA}" stroke="${NERO}" stroke-width="5" stroke-linejoin="round"/><path d="${q}" fill="${NERO}"/>`;
}
function nastroStrada(p, w, f, luce = 1) {                                       // p(t) curva, w(t) larghezza, f fatta
  const pol = (a, b, d) => { const S = [], D = [], n = 60; for (let i = 0; i <= n; i++) { const t = a + (b - a) * i / n, q = p(t), e = p(Math.min(1.001, t + .002)), l = Math.hypot(e[0] - q[0], e[1] - q[1]), nx = -(e[1] - q[1]) / l, ny = (e[0] - q[0]) / l, r = w(t) / 2 + d; S.push([q[0] + nx * r, q[1] + ny * r]); D.push([q[0] - nx * r, q[1] - ny * r]); } return linea(S.concat(D.reverse())) + " Z"; };
  const tondo = (t, d, c) => { const q = p(t); return `<circle cx="${n1(q[0])}" cy="${n1(q[1])}" r="${n1(w(t) / 2 + d)}" fill="${c}"/>`; };
  let s = `<g transform="translate(3,5)" opacity="1"><path d="${pol(0, 1, 2.6)}" fill="${NERO}"/>${tondo(0, 2.6, NERO)}${tondo(1, 2.6, NERO)}</g><path d="${pol(0, 1, 2.8)}" fill="${NERO}"/>${tondo(0, 2.8, NERO)}${tondo(1, 2.8, NERO)}<path d="${pol(0, 1, 0)}" fill="${CREMA}"/>${tondo(1, 0, CREMA)}<path d="${pol(0, f, 0)}" fill="${ROSSO}"/>${tondo(0, 0, ROSSO)}`;
  let d = ""; for (let t = f + .05; t < .985; t += .032) { const a = p(t), b = p(t + .015); d += `M${n1(a[0])},${n1(a[1])}L${n1(b[0])},${n1(b[1])}`; } s += `<path d="${d}" stroke="${BLU}" stroke-opacity="${ST.tratto || .55}" stroke-width="2" stroke-linecap="round"/>`;
  s += `<path d="${linea(filo(u => { const t = u * f, q = p(t), e = p(t + .002), l = Math.hypot(e[0] - q[0], e[1] - q[1]); return [q[0] + (e[1] - q[1]) / l * w(t) * .24, q[1] - (e[0] - q[0]) / l * w(t) * .24]; }, .02, .94, 50))}" fill="none" stroke="${LUCE}" stroke-width="2" stroke-linecap="round"/>`;
  for (const t of [.25, .5, .75]) { const q = p(t), e = p(t + .004), l = Math.hypot(e[0] - q[0], e[1] - q[1]), nx = -(e[1] - q[1]) / l * w(t) * .5, ny = (e[0] - q[0]) / l * w(t) * .5; s += `<path d="M${n1(q[0] - nx)},${n1(q[1] - ny)} L${n1(q[0] + nx)},${n1(q[1] + ny)}" stroke="${NERO}" stroke-width="3.2"/>`; }
  return s;
}
function fumetto(x, y, w, righe, coda, storto, forma) {                           // righe: [[testo, rosso?], ...]
  tinta("fumetto"); const c = 20, h = righe.length * 25 + 23, a = storto; let d;
  if (forma == "tondo") { const r = 21; d = `M${x + r},${y} H${x + w - r} Q${x + w},${y} ${x + w},${y + r} V${y + h - r} Q${x + w},${y + h} ${x + w - r},${y + h} H${coda[0] + 26} L${coda[1]},${y + h + coda[2]} L${coda[0]},${y + h} H${x + r} Q${x},${y + h} ${x},${y + h - r} V${y + r} Q${x},${y} ${x + r},${y} Z`; }
  else { d = `M${x + 12},${y} L${x + w + 8},${y - 3} L${x + w - 6},${y + h + 1} L${coda[0] + 28},${y + h} L${coda[1]},${y + h + coda[2]} L${coda[0]},${y + h} L${x - 6},${y + h + 2} Z`; }
  let s = `<path d="${d}" fill="${NERO}" stroke="${NERO}" stroke-width="4" stroke-linejoin="round" transform="translate(4,5)"/><path d="${d}" fill="${PELLE}" stroke="${NERO}" stroke-width="4" stroke-linejoin="round"/>`;
  righe.forEach((r, i) => s += `<text x="${x + 17}" y="${y + 32 + i * 25}" font-family="R" font-weight="800" font-size="${c}" fill="${NERO}">${r.map(([t, k]) => k ? `<tspan fill="${CIFRE}" font-weight="900" ${QN.celle ? 'style="font-variant-numeric:tabular-nums"' : ""}>${t}</tspan>` : t).join("")}</text>`);
  if (ST.fumetto) s = ST.fumetto(d) + s; return `<g transform="rotate(${a} ${x + w / 2} ${y + h / 2})">${s}</g>`;
}
const barra = col => `<text x="52" y="38" font-family="T" font-weight="600" font-size="17" fill="${col}">09:41</text><g transform="translate(297,25)" fill="${col}"><rect y="8" width="3.2" height="4.6" rx="1"/><rect x="5" y="5.6" width="3.2" height="7" rx="1"/><rect x="10" y="3" width="3.2" height="9.6" rx="1"/><rect x="15" y=".2" width="3.2" height="12.4" rx="1"/><path d="M33,2.4 a13,13 0 0 1 9.2,3.8 l-1.9,1.9 a10.4,10.4 0 0 0 -14.6,0 l-1.9,-1.9 a13,13 0 0 1 9.2,-3.8 Z M33,6.7 a8.8,8.8 0 0 1 6.2,2.5 l-1.9,1.9 a6.1,6.1 0 0 0 -8.6,0 l-1.9,-1.9 a8.8,8.8 0 0 1 6.2,-2.5 Z M33,10.4 a4,4 0 0 1 2.8,1.1 l-2.8,2.4 -2.8,-2.4 a4,4 0 0 1 2.8,-1.1 Z"/><rect x="50" y=".6" width="24" height="12" rx="3.8" fill="none" stroke="${col}" stroke-opacity=".5"/><rect x="51.6" y="2.2" width="20.8" height="8.8" rx="2.4"/><path d="M75.5,4.6 v4 a2.2,2.2 0 0 0 0,-4 Z" opacity=".5"/></g><rect x="134" y="11" width="125" height="37" rx="18.5" fill="#000"/>`;
function tondi(k) {
  tinta("tondi");
  const o = (x, y, d) => `<circle cx="${x + 3}" cy="${y + 5}" r="23" fill="${ROSSO}" stroke="${NERO}" stroke-width="3"/><circle cx="${x}" cy="${y}" r="23" fill="${PELLE}" stroke="${NERO}" stroke-width="3.6"/>` + d;
  const [a, b] = k; return o(...a, `<g fill="${NERO}" transform="translate(${a})"><rect x="-11" y="1" width="5" height="9" rx="1"/><rect x="-5" y="-6" width="5" height="16" rx="1"/><rect x="1" y="-11" width="5" height="21" rx="1"/><rect x="7" y="-3" width="5" height="13" rx="1"/></g>`) +
    o(...b, `<g stroke="${NERO}" stroke-width="2.7" stroke-linecap="round" fill="${PELLE}" transform="translate(${b})"><path d="M-12,-8 H12 M-12,0 H12 M-12,8 H12"/><circle cx="5" cy="-8" r="3.2"/><circle cx="-6" cy="0" r="3.2"/><circle cx="2" cy="8" r="3.2"/></g>`);
}
function titoli(q) {                                                             // tre targhe a scala
  tinta("titoli"); const gg = `${q.giorni || 22} GIORNI`;
  const T = { A: [18, 62, -4, 1], B: [15, 70, -9, 1.04], C: [10, 84, -13, 1.14] }[V], sk = { A: -5, B: -8, C: -11 }[V], sc = q.scatto || 0;
  const w1 = largo(gg, 40) + 30, w2 = largo(q.riga, 21) + 38, w3 = largo("JOLLY 3", 20.5) + 56, d = V == "A" ? 8 : V == "B" ? 13 : 18;
  let s = targa(d + 4, 102, w3, 33, CREMA, `<g transform="translate(${d + 20},105.5) rotate(4)"><rect width="19" height="26" rx="3.4" fill="${ROSSO}" stroke="${NERO}" stroke-width="2.4"/>${stella(9.5, 13, 6.6, CREMA, 0)}</g>` + testo(d + 48, 126.5, "JOLLY 3", 20.5, NERO), 3, [3, 5]);
  s += `<g transform="translate(${n1(-60 * sc * sc)},0) translate(${d},80) scale(1,${n1(100 * (1 - sc * .8)) / 100}) translate(${-d},-80)">` + targa(d, 63, w2, 34, ROSSO, testo(d + 19, 87.8, q.riga, 21, PELLE, 'letter-spacing=".3"'), 3.2, [3, 5]) + `</g>`;
  s += targa(0, 0, w1, 55, PELLE, testo(23, 45, gg, 40, NERO), 4.4, [4, 6]);
  return `<g transform="translate(${T[0]},${T[1]}) rotate(${T[2]} 120 60) skewX(${sk}) scale(${T[3]})">${s}</g>`;
}
// il corpo del numero dipende da quante cifre ha, non da quali: cosi' non balla mentre sale e non arriva mai al traguardo
const corpoNum = p => { const m = { A: 250, B: 234, C: 226 }[V]; return Math.min(C.num, C.num * m / largo(mil(p).replace(/\d/g, "8"), C.num)); };
function numero(passi, colpo) {
  const t = mil(passi), c = corpoNum(passi), w = largo(t, c), al = `letter-spacing="${c * .012}"`, W2 = w + c * .012 * t.length; let s = "";
  if (ST.numero) return [ST.numero(t, c, al, W2), W2];
  if (V != "C") {
    s = testo(6, 7, t, c, ROSSO, `stroke="${ROSSO}" stroke-width="5" stroke-linejoin="round" ${al}`) + testo(0, 0, t, c, CREMA, `stroke="${CREMA}" stroke-width="10" stroke-linejoin="round" ${al}`) + testo(0, 0, t, c, NERO, `stroke="${NERO}" stroke-width="2.2" stroke-linejoin="round" ${al}`);
  } else {                                                                       // C: le cifre crescono verso destra, ognuna un gradino sopra
    let x = 0, a = "", b = "", d = ""; [...t].forEach((z, i) => { const k = .80 + .30 * i / (t.length - 1), y = 0, cc = c * k; const g = (col, sp, dx, dy) => testo(x + dx, y + dy, z, cc, col, `stroke="${col}" stroke-width="${sp}" stroke-linejoin="round"`); for (let e = 9; e > 0; e -= 1.5) a += g(ROSSO, 6, e * .9, e); b += g(CREMA, 11, 0, 0); d += g(NERO, 2.6, 0, 0); x += largo(z, cc) + c * .018; }); s = a + b + d; return [s, x];
  }
  return [s, W2];
}
// ---- le tre composizioni ------------------------------------------------------------------------------------------------
const STR = {                                                                    // curva della strada, larghezza, arrivo (largo, alto, rotazione), raggio di Slo
  A: { p: t => [38 + 312 * t, 773], w: t => 16, fine: [38, 34, 0], r: 17 },
  B: { p: t => [38 + 312 * t, 828 - 64 * t + 6 * Math.sin(t * 10.4)], w: t => 13 + 9 * t, fine: [42, 36, -5], r: 20 },
  C: { p: t => [38 + 300 * Math.pow(t, .92), 834 - 106 * Math.pow(t, 1.3) + 7 * Math.sin(t * 9.4)], w: t => 10 + 20 * t, fine: [48, 40, -9], r: 24 },
};
function comandi(q) {
  tinta("numero"); QN = q; const f = Math.min(1, q.passi / OB), S = STR[V], a = C.ang; let s = "";
  const [n, w] = numero(q.passi), pn = { A: [24, 728, -3, -11, .94], B: [20, 782, -11, -12, .98], C: [14, 792, -17, -13, .92] }[V];
  const su = `su ${mil(OB)}`, cp = { A: 32, B: 34, C: 34 }[V], wt = largo(su, 19) + 26, alto = { A: -58, B: -60, C: -62 }[V];
  s += `<g transform="translate(${pn[0]},${pn[1]}) rotate(${pn[2]}) skewX(${pn[3]}) scale(${n1(pn[4] * 100 * (1 + .07 * (q.colpo || 0))) / 100})">${n}<g transform="translate(${n1((q.larg ? q.larg + corpoNum(q.passi) * .012 * 5 : w) + (V == "C" ? 14 : 15))},0)">${testo(4, alto + 4, "PASSI", cp, ROSSO, `stroke="${ROSSO}" stroke-width="3"`)}${testo(0, alto, "PASSI", cp, NERO, `stroke="${CREMA}" stroke-width="6" paint-order="stroke" stroke-linejoin="round"`)}${tinta("su")}${targa(-6, alto + 10, wt, 31, PELLE, testo(9, alto + 33, su, 19, NERO), 3, [4, 5], ROSSO)}</g></g>`;
  // la strada
  tinta("strada"); const fs = ST.filtroStrada, tut = s; s = nastroStrada(S.p, S.w, Math.min(f, .995));
  const g = (t, k, d) => { const m = S.p(t); s += `<g transform="translate(${n1(m[0])},${n1(m[1] - S.w(t) / 2 + k)}) ${d}</g>`; };
  tinta("fine"); g(0, -1, `rotate(${{ A: 0, B: -3, C: -4 }[V]}) scale(${{ A: 1.05, B: 1, C: .96 }[V]})">${letto()}`);
  { const q = S.p(.945), e = S.p(.95), an = Math.atan2(e[1] - q[1], e[0] - q[0]) * 57.3, w = S.w(.945), z = w / 4; let d = ""; for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) if ((i + j) % 2) d += `M${n1((i - 1.5) * z)},${n1((j - 2) * z)} h${n1(z)} v${n1(z)} h${n1(-z)} Z `; s += `<g transform="translate(${n1(q[0])},${n1(q[1])}) rotate(${n1(an)})"><rect x="${n1(-1.5 * z)}" y="${n1(-w / 2)}" width="${n1(3 * z)}" height="${n1(w)}" fill="${CREMA}"/><path d="${d}" fill="${NERO}"/></g>`; }
  g(.945, 1, `rotate(${S.fine[2]})">${traguardo(S.fine[0], S.fine[1], q.t * .8)}`);
  if (fs) s = `<g filter="url(#${fs})">${s}</g>`; s = tut + s;
  tinta("testina"); const m = S.p(Math.min(f, .93)), r = S.r * (q.presa || 1); s += `<g transform="translate(${n1(m[0])},${n1(m[1])})"><circle r="${n1(r + 2)}" fill="${CREMA}" stroke="${NERO}" stroke-width="2.6"/><g transform="scale(${n1(r / 58 * 100) / 100}) translate(-6,29) rotate(${V == "A" ? 0 : -5})">${testa({ chiuso: q.chiuso })}</g></g>`;
  // i minuti
  const min = `${Math.ceil((OB - q.passi) / 100)} min all'obiettivo`, wm = largo(min, 18.5) + 50, pm = { A: [20, 801, -2, 0], B: [166, 811, -5, 0], C: [168, 810, -7, 0] }[V];
  tinta("minuti"); if (q.passi < OB) s += `<g transform="translate(${pm[0]},${pm[1]}) rotate(${pm[2]}) skewX(-8)">${targa(0, 0, wm - 8, 31, PELLE, testo(15, 23, min, 18.5, NERO) + `<path d="M${n1(wm - 20)},3 h7 l-6,25 h-7 Z M${n1(wm - 9)},3 h7 l-6,25 h-7 Z" fill="${ROSSO}"/>`, 3.2, [3, 5])}</g>`;
  return s;
}
const FR = { prima: q => [[["Quasi a metà:"]], [["ancora "], [mil(4250 - q.passi), 1], [" passi."]]], presa: () => [[["Siamo a metà!"]], [["Il più è partire."]]], dopo: q => [[["Ancora "], [mil(6375 - q.passi), 1], [" passi"]], [["e siamo a tre quarti."]]], arrivo: () => [[["Obiettivo raggiunto!"]], [["Che giornata."]]] };
function prepara(v) {
  V = v; C = CFG[v]; tinta("mondo"); const im = (id, n, w, _, x = 0, y = 0) => { if (ST.forme) return `<g id="${id}"></g>`; const h = w * MIS[n][1] / MIS[n][0]; return `<image id="${id}" href="${P + (ST.cartella || "") + n}.png" x="${x}" y="${y}" width="${w}" height="${h}"/>`; };
  const [sx, sy, sr] = C.sole; let pun = puntini(sx - sr - 70, sy - sr - 70, 420, sy + sr + 70, 7.4, (x, y) => { const d = Math.hypot(x - sx, y - sy), a = Math.atan2(y - sy, x - sx); return d < sr ? 0 : 2.2 * (1 - (d - sr) / 62) * Math.max(0, .35 + .65 * Math.cos(a + .75)); }, BLU);
  $("scena").innerHTML = `<defs><clipPath id="taglio"><path d="M-10,-10 H403 V${n1(C.orlo + 403 * tan(C.ang) + 14)} L-10,${n1(C.orlo + 14)} Z"/></clipPath><clipPath id="tsole"><circle cx="${sx}" cy="${sy}" r="${sr}"/></clipPath>
<filter id="alone" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="${ST.raggio || 2.6}" result="d"/><feFlood flood-color="${ST.alone || CREMA}"/><feComposite in2="d" operator="in" result="c"/><feMerge><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge></filter>${ST.defs ? ST.defs(sx, sy, sr) : ""}</defs>
<rect width="393" height="852" fill="${CREMA}"/><g clip-path="url(#taglio)" id="mondoG"><g id="cielo">${ST.cielo ? ST.cielo(sx, sy, sr) : `${pennello(-50, 176, 380, 96, -36, 4)}${pun}<circle cx="${sx}" cy="${sy}" r="${sr}" fill="${ROSSO}"/>`}</g><g id="nuvole"></g>
<g id="geometria"></g><g id="monte">${im("im", "monte", 900 * C.monte[2], 321 * C.monte[2])}</g><g id="colline">${im("ic", "colline", 820, 349.67)}<g transform="translate(1638.5,0) scale(-1,1)">${im("ic2", "colline", 820, 349.67)}</g>${im("ic3", "colline", 820, 349.67, 1637)}</g><g id="lontano"></g><g id="ombra"></g><g id="medio"></g><g id="ondag"></g></g>
<g id="suolo"></g><g id="pannello"></g><g id="vento"></g><g id="velo"></g><g id="foglie"></g><g id="slo" ></g><g id="davanti"></g><g id="ramo">${im("ira", "acero", 236)}</g><g id="ui"></g>${ST.grana === undefined ? `<image href="${P}grana.png" width="393" height="852"/>` : ST.grana}<g id="sopra"></g>`;
  $("lontano").innerHTML = `<g id="lt"><g id="treno">${im("it", "treno", 300, 101)}</g>${[-4, -3, -2, -1, 0, 1, 2].map(i => im("if" + (i + 4), "ferrovia", 240, 0, i * 230.4)).join("")}</g>`;
  $("medio").innerHTML = im("ife", "ferrovia", 338) + im("ipo", "ponte", 568, 231.33) + im("ite", "tempio", 408 * C.tempio) + im("ica", "casa", 338, 285.33);
}
function disegna(t, q0) {
  const q = Object.assign({ passi: 5100, t, riga: "METÀ È FATTA", frase: "dopo", corsa: 0 }, q0 || (window.regia ? regia(t) : {})), s = q.corsa, A = C.ang, y0 = C.orlo - C.strada - 26, [px, k] = C.slo;
  _id = 0; const tv = q.tv ?? t, piede = y0 + 9 + px * tan(A);
  const pos = (id, tr) => $(id).setAttribute("transform", tr), G = (id, h) => $(id).innerHTML = h;
  const nv = { A: [[250, 262, .95, 3], [292, 176, .8, 8], [-60, 300, .8, 5]], B: [[262, 300, 1.05, 3], [270, 150, .95, 8], [-50, 292, .9, 5]], C: [[-60, 300, .9, 3], [300, 168, .7, 8]] }[V];
  if (ST.vivo) { tinta("mondo"); G("cielo", ST.cielo(...C.sole, s)); }                                 // il cielo che scorre
  tinta("nuvole"); G("nuvole", (ST.nuvole === 0 ? [] : ST.nuvole || nv).map((n, i) => nuvola(((n[0] + 230 - s * (.06 + .03 * i) * (ST.passo ? .4 : 1) - tv * (ST.passo ? 1.2 : 3)) % 760 + 760) % 760 - 230, n[1], n[2], n[3])).join("") + (V == "A" ? "" : Array.from({ length: V == "B" ? 9 : 16 }, (_, i) => { const r = sorte(i + 40), l = 60 + 130 * r(), x = ((r() * 700 - s * (.3 + .3 * r()) - tv * 60 * C.vento) % 700 + 700) % 700 - 180; return scheggia(x, 110 + 260 * r() + x * tan(A), l, 2.4 + 3 * r(), i % 3 ? CREMA : BLU, A); }).join("")));
  pos("monte", `translate(${n1(C.monte[0] - s * .08)},${C.monte[1]}) skewY(${C.sk[0]})`);
  const hc = { A: 338, B: 372, C: 400 }[V]; pos("colline", `translate(0,${hc}) skewY(${C.sk[1]}) translate(${n1(-90 - (s * .22) % 1637)},0)`);
  const dl = -s * .42; pos("lontano", `translate(0,${y0}) skewY(${C.sk[2]})`);
  const L = { A: [-120, -262, 230, -286], B: [-150, -300, 236, -304], C: [-190, -270, 262, -322] }[V]; pos("lt", `translate(${n1(L[0] + dl)},${L[1]})`); pos("treno", `translate(${n1(q.treno === undefined ? -40 : q.treno - L[0] - dl)},9)`);
  G("ombra", ""); const m = C.medio; pos("medio", `translate(0,${n1(y0 + 5 + 393 * (tan(A) - tan(C.sk[2])) * 1)}) skewY(${C.sk[2]}) translate(${n1(-s * .8)},0) scale(${m})`);
  const M = { A: [-420, 130, -1100], B: [-408, 112, -1100], C: [-420, 170, -1100] }[V]; if (!ST.mondoFisso) { $("ipo").setAttribute("x", M[0]); $("ipo").setAttribute("y", -MIS.ponte[1]); $("ite").setAttribute("x", M[1]); $("ite").setAttribute("y", -MIS.tempio[1] * C.tempio); $("ica").setAttribute("x", M[2]); $("ica").setAttribute("y", -MIS.casa[1]); $("ife").setAttribute("x", M[0] - 316); $("ife").setAttribute("y", -MIS.ferrovia[1]); }
  if (V == "C") G("ondag", onda(60, 316, .84, -6, t * .5)); 
  tinta("suolo"); const info = { t, tv, s, q, via: Math.min(1, q.passi / OB), A, y0, px, piede, k, L0: C.orlo, L1: C.orlo + 403 * tan(A) }; if (ST.mondoFisso) ST.mondoFisso(info); if (ST.mondo) { G("geometria", ST.mondo(info)); (ST.via || ["monte", "colline", "lontano", "medio"]).forEach(i => $(i).setAttribute("display", "none")); }
  G("suolo", ST.suolo ? ST.suolo(info) : `<g transform="translate(0,${n1(y0)}) skewY(${A})">${selciato(s)}</g>`);
  const L0 = C.orlo, L1 = C.orlo + 403 * tan(A);
  tinta("pannello"); const mare = V == "A" ? (tinta("onde"), (ST.onde || flutti)(838, 13, 3, t * .8, s * .3)) : ""; tinta("pannello"); G("pannello", ST.pannello ? ST.pannello(info) + mare : `<path d="M-10,${L0 + 2} L403,${n1(L1)} V862 H-10 Z" fill="${CREMA}"/>` + puntini(-6, L0 - 80, 90, 862, 8, (x, y) => Math.max(0, 3.2 * (1 - Math.hypot(x + 10, (y - L0 - 30) * .7) / 96)) * (y > L0 + x * tan(A) + 9 ? 1 : 0), ROSSO) + puntini(290, L1, 400, 862, 8, (x, y) => Math.max(0, 2.6 * (1 - Math.hypot(x - 400, (y - 740) * .55) / 90)), BLU) + mare +
    `<path d="M-10,${L0 - 1} L403,${n1(L1 - 1)}" stroke="${NERO}" stroke-width="${V == "A" ? 7 : 9}"/>`);
  // polvere e linee dietro Slo
  tinta("polvere"); if (ST.velo) G("velo", ST.velo(info));
  const f = q.fase ?? .02, py = x => y0 + 9 + x * tan(A); let pv = "";
  for (let i = 0; i < 5; i++) { const z = ((f * 2 + i / 5) % 1), x = px - 40 * k - 62 * z * (1 + C.vento * .5), r = (5 + 13 * Math.sin(Math.PI * Math.min(1, z * 1.1 + .12))) * (.7 + .25 * k); pv += `<g transform="translate(${n1(x)},${n1(py(x) - 4 - r * .7 - 14 * z)})"><circle r="${n1(r + 3)}" fill="${NERO}"/><circle r="${n1(r)}" fill="${CREMA}"/><path d="M${n1(-r * .5)},${n1(r * .1)} a${n1(r * .55)},${n1(r * .55)} 0 0 1 ${n1(r * .8)},${n1(-r * .4)}" fill="none" stroke="${NERO}" stroke-width="2"/></g>`; }
  for (let i = 0; i < 6 * C.vento + 1; i++) { const r = sorte(i * 9 + 2), z = ((tv * (1.3 + r()) + r()) % 1 + 1) % 1, l = (46 + 70 * r()) * (.6 + .5 * C.vento), x = px - 30 * k - l - 60 * z, y = py(px) - k * (34 + 136 * r()); pv += scheggia(x, y, l, 3 + 2.4 * r(), CREMA, A); }
  G("vento", ST.scia ? ST.scia(info) : (q.moto ?? 1) < .4 ? "" : pv);
  tinta("slo"); if (!ST.passo) $("slo").setAttribute("filter", `url(#${ST.filtroSlo || "alone"})`); pos("slo", `translate(${px},${n1(piede)}) rotate(${n1(A * .35)}) scale(${k})`); G("slo", ST.passo ? passo({ fase: f, chiuso: q.chiuso || 0, bocca: q.bocca || 0, moto: q.moto ?? 1 }) : slo(Object.assign({ fase: f, chiuso: q.chiuso || 0, bocca: q.bocca ?? (V == "A" ? 0 : .75), moto: q.moto ?? 1 }, C.posa)));
  // davanti a tutto: ciuffi, foglie nel vento, il ramo d'acero
  tinta("davanti"); let die = "", dv = ST.ciuffi ? ST.ciuffi(info) : `<g transform="translate(0,${n1(y0)}) skewY(${A})">${V == "A" ? ciuffi(s * 1.15) : ciuffi(s * 1.25)}</g>`;
  const FG = { A: [[336, 330, 13, 30, .8], [30, 268, 11, 200, .6], [372, 470, 15, 100, .9]], B: [[372, 372, 17, 40, .8], [20, 392, 14, 200, .7], [300, 330, 11, 120, .5], [380, 584, 40, -30, .9], [12, 668, 30, 160, .8], [262, 252, 10, 80, .8]], C: [[380, 470, 26, 40, .8], [22, 330, 18, 200, .7], [120, 300, 12, 120, .5], [388, 596, 56, -30, .9], [4, 690, 46, 160, .8], [330, 520, 14, 80, .6], [352, 290, 12, 10, .8]] }[V];
  if ((ST.per || {}).foglie) tinta("foglie");
  FG.forEach(([x, y, r, g, sc], i) => { const v = 60 + r * 5, z = tv * v * C.vento + (q.foglie || 0) * r * .012, X = ((x + 90 - z) % 620 + 620) % 620 - 90, F = foglia(X, y - (X - x) * tan(-A) * .8 + 14 * (Math.sin(tv * 3 + i) - Math.sin(i)), r, g - tv * 90 * (i % 2 ? 1 : -1), sc * (.75 + .25 * Math.cos(tv * 5)), r > 24 ? 4 : 1.7); if (r > 24) dv += F; else die += F; });
  $("foglie").innerHTML = die;
  G("davanti", dv); const ra = q.ramo ?? -1; pos("ramo", ra > 0 && ra < 1 ? `translate(${n1(lerp(470, -560, ra))},${n1(lerp(255, 430, ra))}) rotate(${n1(lerp(-24, 10, ra))}) scale(1.75)` : "translate(-9999,0)");
  const cod = { A: [24, 303, 212, [82, 128, 14], -1.5, "tondo"], B: [22, 276, 212, [96, 172, 26], -5, "taglio"], C: [158, 232, 212, [212, 192, 34], -7, "taglio"] }[V];
  const righe = FR[q.frase](q).map(r => r.map(z => z)); const e = q.entra ?? 1; let fu = fumetto(cod[0], cod[1], q.fw || cod[2], righe, ...cod.slice(3)); if (e < 1) fu = `<g transform="translate(${cod[3][1]},${cod[1] + 90}) scale(${n1(e * 100) / 100}) translate(${-cod[3][1]},${-cod[1] - 90})">${fu}</g>`;
  G("ui", titoli(q) + tondi({ A: [[307, 88], [360, 88]], B: [[306, 90], [359, 80]], C: [[308, 92], [361, 76]] }[V]) + (e > .02 ? fu : "") + comandi(q)); G("sopra", barra(ST.barra || BASE.NERO) + (q.sopra || ""));
}
window.avvia = async (v, stile, stato) => { ST = stile ? STILI[stile] : {}; if (stato) window.regia = () => stato;  await document.fonts.load("20px AN"); await document.fonts.load("800 20px R"); await document.fonts.load("600 17px T"); prepara(v); await Promise.all([...document.querySelectorAll("image")].map(i => { const m = new Image(); m.src = i.href.baseVal; return m.decode(); })); disegna(0); await new Promise(r => setTimeout(r, 500)); window.pronta = true; };
