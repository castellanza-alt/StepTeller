// T-044, R4 «Disegnato ma ricco»: i pezzi della P2 ridisegnati col dettaglio che mancava (tegole, finestre, legno, rami, pietre, retino nelle ombre).
// Solo forme e linee, nessuna immagine: ogni pezzo si rifa' in Rive o come forma nativa. Tavolozza: SEI (sobrio.js).
const cr = (d, sp = 1.5, col = SEI.notte, a = "") => `<path d="${d}" fill="none" stroke="${col}" stroke-width="${sp}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
const forma4 = (d, c, sp = 2.8, col = SEI.notte) => `<path d="${d}" fill="${c}" ${sp ? `stroke="${col}" stroke-width="${sp}" stroke-linejoin="round" stroke-linecap="round"` : ""}/>`;
const dentro4 = (id, d, x) => `<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${x}</g>`;
let nd = 0;
// un ciuffo di foglie: bordo a lobi
const ciuffo4 = (x, y, a, b, n, g = 0) => { const P = Array.from({ length: n }, (_, i) => { const t = 2 * Math.PI * (i + g) / n; return [x + a * Math.cos(t), y + b * Math.sin(t)]; }); return "M" + P.map(([u, v], i) => { const [p, q] = P[(i + 1) % n], r = Math.hypot(p - u, q - v) * .56; return `${i ? "" : n1(u) + "," + n1(v)} A${n1(r)},${n1(r)} 0 0 1 ${n1(p)},${n1(q)}`; }).join("") + " Z"; };
// foglioline: archetti radi, mai uno sull'altro
const segni4 = (x, y, w, h, n, seme, col, sp = 1.3) => { const r = sorte(seme); let d = ""; const f = 6.283 * r(); for (let i = 0; i < n; i++) { const t = f + 6.283 * i / n, u = x + w * .52 * Math.cos(t), v = y + h * .46 * Math.sin(t); d += `M${n1(u - 2.4)},${n1(v + 1)} q2.400,-3.400 4.800,0 `; } return cr(d, sp, col); };
function albero4(x, y, r, luce, G, seme) {                          // tronco con rami, chioma a ciuffi in tre toni
  const T = `M${x - 5},${G + 4} C${x - 3},${G - 20} ${x - 4},${y + r * .7} ${x - 2.4},${y + r * .1} H${x + 2.6} C${x + 3},${y + r * .7} ${x + 3},${G - 20} ${x + 6},${G + 4} Z`;
  let t = forma4(T, SEI.sabbia, 2.4) + cr(`M${x + 1.4},${G} C${x + 2},${G - 16} ${x + .5},${n1(y + r * .9)} ${x + 1},${n1(y + r * .6)} M${x - 2},${G - 8} v-8 M${x - 1.500},${G - 26} v-6`, 1.2);
  t += cr(`M${x},${n1(y + r * .8)} L${n1(x - r * .55)},${n1(y + r * .34)} M${x},${n1(y + r * .62)} L${n1(x + r * .6)},${n1(y + r * .22)}`, 4.6) + forma4(ciuffo4(x, y - r * .12, r * .92, r * .74, 13, .3), SEI.notte, 2.8);
  const C = [[.02, .22, .50, .30], [-.60, .20, .40, .28], [.60, .18, .40, .28], [-.42, -.22, .44, .32], [.40, -.26, .46, .32], [-.02, -.60, .46, .30]];
  C.forEach(([u, v, a, b], i) => { const X = x + u * r, Y = y + v * r; t += forma4(ciuffo4(X, Y, a * r, b * r, 9, i * .37), SEI.medio, 1.9) + forma4(ciuffo4(X - r * .06, Y - r * .10, a * r * .66, b * r * .50, 7, i * .53), i % 3 == 1 ? SEI.crema : luce, 0) + segni4(X - r * .05, Y - r * .08, a * r * .62, b * r * .5, 3, seme + i * 7, SEI.notte, 1.1); });
  return t;
}
function pino4(x, G, h) {                                             // cinque palchi con le punte
  let t = forma4(`M${x - 3.5},${G} V${n1(G - h * .3)} H${x + 3.5} V${G} Z`, SEI.sabbia, 2.2); const n = 5;
  for (let k = 0; k < n; k++) { const b = G - h * (.16 + .155 * k), w = h * (.27 - .043 * k), a = h * .27, m = 6; let d = `M${x},${n1(b - a)} Q${n1(x + w * .35)},${n1(b - a * .35)} ${n1(x + w)},${n1(b)}`; for (let i = 1; i <= m; i++) { const u = x + w - 2 * w * i / m; d += ` L${n1(u + w / m)},${n1(b - 5.5)} L${n1(u)},${n1(b + (i == m ? 0 : 1.5))}`; } t += forma4(d + ` Q${n1(x - w * .35)},${n1(b - a * .35)} ${x},${n1(b - a)} Z`, SEI.medio, 2.2) + cr([-.5, -.16, .2].map(q => `M${n1(x + q * w * .4)},${n1(b - a * .62)} L${n1(x + q * w * 1.1)},${n1(b - a * .22)}`).join(" "), 1.3); }
  return t;
}
// un tetto di tegole: colmo, coppi, gronda con le teste tonde e trave rossa sotto
function tetto4(x, y, w, h, righe = 9) {
  const c = w * .36, sag = 4.5, F = (u, v) => { const X = x + u * (c + (w - c) * Math.pow(v, 1.25)), g = y - h + h * Math.pow(v, .62) + sag * v * (1 - u * u) - sag * .55 * v * Math.pow(Math.abs(u), 6); return [X, g]; };
  const L = Array.from({ length: 21 }, (_, i) => F(-1 + i / 10, 1)), S = v => Array.from({ length: 9 }, (_, i) => F(v, i / 8)), pt = P => P.map(q => n1(q[0]) + "," + n1(q[1])).join(" L");
  let t = cr("M" + pt(L.map(([u, v]) => [x + (u - x) * .93, v + 3.4])), 3.4, SEI.notte) + cr("M" + pt(L.map(([u, v]) => [x + (u - x) * .90, v + 3.6])), 1.8, SEI.rosso);
  t += forma4("M" + pt(S(-1)) + " L" + pt(L) + " L" + pt(S(1).reverse()) + " Z", SEI.notte, 2.6);
  t += cr(Array.from({ length: righe }, (_, i) => "M" + pt(S(-1 + 2 * (i + .5) / righe).slice(0, 8))).join(" "), 1.5, SEI.medio) + cr([.45, .74].map(v => "M" + pt(Array.from({ length: 13 }, (_, i) => F(-.94 + 1.88 * i / 12, v)))).join(" "), .8, SEI.notte);
  t += L.filter((_, i) => i > 0 && i < 20).map(([u, v]) => `<circle cx="${n1(u)}" cy="${n1(v - .6)}" r="1.250" fill="${SEI.crema}"/>`).join("");
  return t + forma4(`M${n1(x - c - 2)},${n1(y - h - 3.6)} H${n1(x + c + 2)} V${n1(y - h + .8)} H${n1(x - c - 2)} Z`, SEI.sabbia, 2);
}
const grata4 = (x, y, w, h, c = SEI.crema, nx = 2, ny = 2) => forma4(`M${x},${y} h${w} v${h} h${-w} Z`, c, 1.8) + cr(Array.from({ length: nx - 1 }, (_, i) => `M${n1(x + w * (i + 1) / nx)},${y} v${h}`).join(" ") + Array.from({ length: ny - 1 }, (_, i) => ` M${x},${n1(y + h * (i + 1) / ny)} h${w}`).join(""), 1);
function pagoda4(x, y) {
  let t = cr(`M${x},${y - 112} V${y - 162}`, 6.4) + cr(`M${x},${y - 122} V${y - 161}`, 2, SEI.arancio) + [0, 1, 2, 3, 4].map(k => `<ellipse cx="${x}" cy="${n1(y - 130 - k * 5.6)}" rx="${n1(6.4 - k * .8)}" ry="1.900" fill="${SEI.arancio}" stroke="${SEI.notte}" stroke-width="1.500"/>`).join("");
  [[0, 28, 55], [43, 23, 47], [83, 18, 39]].forEach(([b, w, r], k) => {
    const Y = y - b; t += forma4(`M${x - w},${Y} V${Y - 30} H${x + w} V${Y} Z`, SEI.rosso, 2.6) + grata4(x - w * .84, Y - 18, w * .42, 11, SEI.crema) + grata4(x + w * .42, Y - 18, w * .42, 11, SEI.crema) + grata4(x - w * .30, Y - 19, w * .60, 19, k ? SEI.arancio : SEI.crema, 4, 3) + cr(`M${n1(x - w * .36)},${Y} v-24 M${n1(x + w * .36)},${Y} v-24`, 1.6);
    if (k) t += forma4(`M${x - w - 7},${Y - 6} H${x + w + 7} V${Y - 3.500} H${x - w - 7} Z`, SEI.rosso, 1.4) + cr(Array.from({ length: 9 }, (_, i) => `M${n1(x - w - 5 + (2 * w + 10) * i / 8)},${Y - 4} v6`).join(" "), 1.4);
    t += tetto4(x, Y - 27, r, 15, 11 - k * 2);
  });
  return t + forma4(`M${x - 40},${y - 4} H${x + 40} V${y + 3} H${x - 40} Z`, SEI.crema, 2.2) + cr([-26, -12, 3, 17, 30].map(q => `M${x + q},${y - 3} v5`).join(" "), 1.1);
}
function muro4(id, d, x0, x1, y0, y1, seme) {                        // muro di pietre a secco: file sfalsate, luce crema, ombra sabbia e blu
  const r = sorte(seme); let s = "", y = y0, k = 0;
  while (y < y1) { const h = 10 + 4 * r(); let x = x0 - 14 * r(); while (x < x1) { const w = 13 + 13 * r(), j = () => (r() - .5) * 3, f = r(); s += forma4(`M${n1(x + 1 + j())},${n1(y + 1 + j())} L${n1(x + w * .5)},${n1(y + j())} L${n1(x + w - 1 + j())},${n1(y + 1 + j())} L${n1(x + w + j())},${n1(y + h - 1 + j())} L${n1(x + w * .45)},${n1(y + h + j())} L${n1(x + j())},${n1(y + h - 1 + j())} Z`, f < .56 ? SEI.crema : f < .86 ? SEI.sabbia : SEI.medio, 1.5); x += w; } y += h; k++; }
  return dentro4(id, d, `<path d="${d}" fill="${SEI.notte}"/>` + s + puntini(x0 + (x1 - x0) * .55, y0, x1, y1, 4.6, u => Math.max(0, 1.9 * (u - x0 - (x1 - x0) * .55) / ((x1 - x0) * .45)), SEI.notte)) + cr(d, 2.8);
}
function ponte4(x, w, G) {                                            // assi, corrimano doppio, montanti col pomolo, legno venato, riflesso
  const a = G - 30, A4 = 27, f = u => a - A4 * Math.sin(Math.PI * u), P = (d, p = 0, q = 1) => Array.from({ length: 25 }, (_, j) => { const u = p + (q - p) * j / 24; return n1(x + w * u) + "," + n1(f(u) + d); }), ri = (d, p, q) => "M" + P(d, p, q).join(" L");
  let t = [9, 6.500].map((s, k) => cr([-19, -10].map(d => ri(d)).join(" "), k ? 2.7 : 5, k ? SEI.rosso : SEI.notte)).join("");
  t += forma4("M" + P(0).join(" L") + " L" + P(13).reverse().join(" L") + " Z", SEI.rosso, 2.8) + cr(ri(4.6), 1.4) + cr(Array.from({ length: 23 }, (_, i) => { const u = (i + 1) / 24; return `M${n1(x + w * u)},${n1(f(u) + .5)} v4`; }).join(" "), 1.2) + cr([[.06, .20], [.30, .42], [.52, .69], [.78, .93]].map(([p, q]) => ri(8.600, p, q)).join(" "), 1.1) + cr(ri(1.9, .03, .97), 1.1, SEI.crema);
  const pal = [0, .125, .25, .375, .5, .625, .75, .875, 1].map(u => { const X = x + w * u, Y = f(u), e = u == 0 || u == 1, m = e ? 4.2 : 2.5, h = e ? 29 : 22; return forma4(`M${n1(X - m)},${n1(Y + 4)} V${n1(Y - h)} h${2 * m} V${n1(Y + 4)} Z`, SEI.rosso, 2) + forma4(`M${n1(X - m - .8)},${n1(Y - h)} Q${n1(X - m)},${n1(Y - h - 6)} ${n1(X)},${n1(Y - h - 7.5)} Q${n1(X + m)},${n1(Y - h - 6)} ${n1(X + m + .8)},${n1(Y - h)} Z`, SEI.arancio, 1.7); }).join("");
  const testa = X => forma4(`M${X - 8},${G + 6} V${a + 5} h16 V${G + 6} Z`, SEI.crema, 2.4) + cr(`M${X - 7},${a + 14} h14 M${X - 7},${a + 23} h14 M${X},${a + 6} v8 M${X - 3},${a + 14} v9 M${X + 2},${a + 23} v9`, 1.2);
  return t + pal + testa(x) + testa(x + w);
}
function acqua4(a, b, y, G, x, w) {                                   // specchio d'acqua piatto: tratti orizzontali e il riflesso rosso del ponte
  const r = sorte(91); let d = "", e = ""; for (let i = 0; i < 26; i++) { const u = a + (b - a) * r(), v = y + 5 + (G - y) * r(), l = 8 + 20 * r(); d += `M${n1(u)},${n1(v)} h${n1(l)} `; } for (let i = 0; i < 9; i++) { const u = x + w * (.12 + .76 * r()), v = y + 14 + 26 * r(); e += `M${n1(u)},${n1(v)} h${n1(7 + 12 * r())} `; }
  const q = `M${a},${y} H${b} V${G + 8} H${a} Z`; return dentro4("aq4", q, `<path d="${q}" fill="${SEI.medio}"/>` + puntini(a, y, b, y + 20, 4.6, (u, v) => Math.max(0, 1.8 * (1 - (v - y) / 18)), SEI.notte) + cr(e, 2.2, SEI.rosso) + cr(d, 1.7, SEI.crema)) + cr(`M${a},${y} H${b}`, 2.4);
}
const cespo4 = (a, b, G, seme, luce) => { const n = Math.max(1, Math.round((b - a) / 25)), r = sorte(seme); let u = "", v = ""; for (let k = 0; k <= n; k++) { const x = a + (b - a) * k / n, q = 14 + 6 * r(); u += forma4(ciuffo4(x, G - q * .30, q, q * .86, 9, r()), SEI.notte, 2.6); v += forma4(ciuffo4(x - 1, G - q * .36, q * .74, q * .58, 8, r()), SEI.medio, 0) + forma4(ciuffo4(x - 3, G - q * .62, q * .38, q * .24, 6, r()), k % 4 == 1 ? luce : SEI.crema, 0) + segni4(x, G - q * .3, q * .7, q * .5, 3, seme + k, SEI.notte, 1.1); } return u + v; };
function lanterna4(x, G) { return forma4(`M${x - 9},${G + 4} L${x - 6},${G - 26} H${x + 6} L${x + 9},${G + 4} Z`, SEI.crema, 2.4) + cr(`M${x - 7},${G - 14} h14 M${x - 8},${G - 5} h16 M${x},${G - 26} v12 M${x - 3},${G - 14} v9 M${x + 3},${G - 5} v8`, 1.2) + puntini(x, G - 26, x + 8, G + 4, 4, u => Math.max(0, .19 * (u - x)), SEI.notte) + forma4(`M${x - 13},${G - 30} H${x + 13} V${G - 26} H${x - 13} Z`, SEI.sabbia, 1.9) + forma4(`M${x - 10},${G - 46} H${x + 10} V${G - 30} H${x - 10} Z`, SEI.rosso, 2.2) + grata4(x - 6.5, G - 43.5, 13, 11, SEI.arancio, 2, 2) + tetto4(x, G - 47, 20, 9, 7) + forma4(`M${x - 2.500},${G - 60} Q${x},${G - 69} ${x + 2.500},${G - 60} Z`, SEI.arancio, 1.6); }
function casona4(x, G) {
  const M = `M${x},${G + 4} V${G - 46} H${x + 96} V${G + 4} Z`; return forma4(M, SEI.crema, 2.8) + puntini(x + 60, G - 46, x + 95, G + 2, 4.6, u => Math.max(0, 1.8 * (u - x - 60) / 35), SEI.notte) + cr(`M${x},${G - 32} h96 M${x + 32},${G - 46} V${G + 4} M${x + 64},${G - 46} V${G + 4}`, 2) + forma4(`M${x},${G - 10} h32 v14 h-32 Z M${x + 64},${G - 10} h32 v14 h-32 Z`, SEI.sabbia, 1.9) + cr([6, 13, 20, 26, 70, 77, 84, 90].map(q => `M${x + q},${G - 9} v12`).join(" "), 1) + grata4(x + 5, G - 28, 22, 15, SEI.arancio, 4, 2) + grata4(x + 69, G - 28, 22, 15, SEI.arancio, 4, 2) + grata4(x + 35, G - 30, 13, 33, SEI.crema, 2, 5) + grata4(x + 48, G - 30, 13, 33, SEI.crema, 2, 5) + tetto4(x + 48, G - 45, 66, 24, 17);
}
const sasso4 = (x, y, w, h) => { const d = `M${x - w},${y} L${n1(x - w * .86)},${n1(y - h * .62)} L${n1(x - w * .3)},${y - h} L${n1(x + w * .42)},${n1(y - h * .88)} L${n1(x + w * .9)},${n1(y - h * .4)} L${x + w},${y} Z`; return forma4(d, SEI.sabbia, 2.4) + forma4(`M${n1(x - w * .86)},${n1(y - h * .62)} L${n1(x - w * .3)},${y - h} L${n1(x + w * .42)},${n1(y - h * .88)} L${n1(x + w * .05)},${n1(y - h * .52)} Z`, SEI.crema, 1.4) + cr(`M${n1(x + w * .05)},${n1(y - h * .52)} L${n1(x + w * .2)},${n1(y - h * .16)} M${n1(x - w * .5)},${n1(y - h * .5)} L${n1(x - w * .4)},${n1(y - h * .2)}`, 1.2); };
const steccato4 = (x, n, G) => forma4(`M${x},${G - 21} h${n * 22} v5.500 h${-n * 22} Z M${x},${G - 9} h${n * 22} v5.500 h${-n * 22} Z`, SEI.rosso, 2) + Array.from({ length: n + 1 }, (_, i) => forma4(`M${x - 3.5 + i * 22},${G + 4} V${G - 27} l3.500,-4 l3.500,4 V${G + 4} Z`, SEI.rosso, 2) + cr(`M${x + i * 22},${G - 20} v18`, 1)).join("");
// il monte di oggi ridotto a poligoni (monte-r4.js): sagoma, neve a lame, gole scure
const monte4 = via => { const [x, y] = C.monte; return `<g transform="translate(${n1(x - (via - .6) * 40)},${y})">` + forma4(MONTE4.sagoma, SEI.medio, 3) + `<path d="${MONTE4.gole}" fill="${SEI.notte}" fill-rule="evenodd"/><path d="${MONTE4.neve}" fill="${SEI.crema}" fill-rule="evenodd"/>` + cr(MONTE4.sagoma, 3) + "</g>"; };
// colline con filari e case con tegole e finestre
function colline4(s) {
  const HC = [[34, SEI.medio, .35, 2, 0], [36, SEI.notte, .5, 3, 2], [60, SEI.notte, .4, 2, 4]], oc = { amp: 15, k: 2, f: 2.2 }, B = bordi(404, HC, oc.amp, oc.k, oc.f), r = sorte(12); let c = "", a = "", f = "";
  for (const [x, w, h, k] of [[20, 24, 19, 0], [47, 20, 15, 1], [204, 22, 17, 1], [229, 26, 23, 0], [258, 20, 15, 1], [284, 22, 21, 0], [470, 22, 19, 0], [496, 19, 24, 1], [518, 24, 16, 0], [640, 22, 20, 1], [666, 22, 15, 0]]) { const y = B[0](x + w / 2) + 8, q = k ? SEI.notte : SEI.rosso; c += forma4(`M${x},${n1(y)} v${-h} h${w} v${h} Z`, SEI.crema, 1.9) + cr(`M${n1(x + w * .22)},${n1(y - h + 6)} v4.500 M${n1(x + w * .5)},${n1(y - h + 6)} v4.500 M${n1(x + w * .78)},${n1(y - h + 6)} v4.500`, 2.4) + forma4(`M${x - 4},${n1(y - h)} L${n1(x + w * .2)},${n1(y - h - 9)} H${n1(x + w * .8)} L${x + w + 4},${n1(y - h)} Z`, q, 1.9) + cr([.2, .4, .6, .8].map(u => `M${n1(x + w * (.2 + .6 * u))},${n1(y - h - 8)} L${n1(x - 2 + (w + 4) * u)},${n1(y - h - 1)}`).join(" "), 1, k ? SEI.medio : SEI.notte); }
  for (let x = 4; x < GIRO; x += 9 + 9 * r()) { const y = B[1](x) + 3, h = 8 + 7 * r(); a += `M${n1(x - 4.5)},${n1(y)} L${n1(x)},${n1(y - h)} L${n1(x + 4.5)},${n1(y)} Z `; }
  let bo = ""; for (let k = 0; k < 5; k++) for (let x = 6 + (k % 2) * 13; x < GIRO; x += 26) { const y = B[1](x) + 16 + k * 25 + 5 * r(); bo += `M${n1(x - 11)},${n1(y + 5)} q-1,-9 7,-9 q5,-7 10,-1 q7,-1 6,8 `; }
  for (let x = 0; x < GIRO; x += 17) { const y = B[0](x); f += `M${n1(x)},${n1(y + 10)} q4,-3 8,0 M${n1(x + 7)},${n1(y + 19)} q4,-3 8,0 `; }
  return gira(s, .22, c) + fasce(404, HC.slice(0, 1).concat([[200, SEI.medio]]), Object.assign({ s: (s * .22) % GIRO, sp: 2.4 }, oc)) + gira(s, .22, cr(f, 1.3)) + gira(s, .22, `<path d="${a}" fill="${SEI.notte}"/><path d="M0,${n1(B[1](0))} ${Array.from({ length: 80 }, (_, i) => "L" + n1((i + 1) * GIRO / 80) + "," + n1(B[1]((i + 1) * GIRO / 80))).join(" ")} V600 H0 Z" fill="${SEI.notte}"/>` + cr(bo, 1.8, SEI.medio));
}
function viadotto4(s, DV, G, treno) {                                 // basso: passa dietro al fumetto e lascia libero il monte
  const pila = x => forma4(`M${x + 112},${DV + 12} h15 l3,${G - DV} h-21 Z`, SEI.medio, 2.4) + cr(Array.from({ length: 12 }, (_, i) => `M${x + 112},${DV + 24 + i * 12} h15 M${x + (i % 2 ? 116 : 122)},${DV + 24 + i * 12} v12`).join(" "), 1.1) + forma4(`M${x + 107},${DV + 12} h25 v5 h-25 Z`, SEI.sabbia, 2), palo = x => forma4(`M${x - 2.2},${DV} V${DV - 34} h4.400 V${DV} Z M${x - 10},${DV - 30} h20 v3.600 h-20 Z`, SEI.sabbia, 1.9) + `<circle cx="${x - 8}" cy="${DV - 32}" r="2" fill="${SEI.notte}"/><circle cx="${x + 8}" cy="${DV - 32}" r="2" fill="${SEI.notte}"/>`, K = [0, 1, 2, 3, 4, 5], filo = K.map(k => `M${k * 131 + 5 + 4},${DV - 33} q61,9 123,0`).join(" ");
  const carro = [0, 1, 2].map(k => { const x = treno + k * 71 - 1; return cr(`M${x + 3},${DV - 11} H${x + 64}`, 1.6, SEI.crema) + cr(`M${x + 34},${DV - 14} v11 M${x + 7},${DV - 28} h50`, 1.1); }).join("");
  return gira(s, .42, cr(filo, 1.3) + K.map(k => palo(k * 131 + 5)).join("")) + trenoPop({ rosso: SEI.rosso, muro: SEI.crema, vetro: SEI.notte }, DV, treno) + carro + gira(s, .42, K.map(k => pila(k * 131)).join("") + forma4(`M-2,${DV} H788 V${DV + 13} H-2 Z`, SEI.crema, 0) + cr(Array.from({ length: 60 }, (_, i) => `M${n1(i * 13.1 + 6)},${DV + 1} v5.500`).join(" "), 1.2) + cr(`M-2,${DV} H788 M-2,${DV + 6.5} H788 M-2,${DV + 13} H788`, 1.9));
}
function mondoR4(i) {
  const s = i.s, G = i.y0 + 6, Y = G - 48;
  let t = monte4(i.via) + `<rect x="-5" y="350" width="405" height="210" fill="${SEI.medio}"/>` + colline4(s) + viadotto4(s, 344, G, i.q.treno ?? 92);
  const PG = `M262,${Y + 2} C270,${Y - 34} 290,${G - 102} 308,${G - 104} H392 C406,${G - 102} 420,${Y - 30} 430,${Y + 2} Z`;
  t += gira(s, .8, pino4(216, G + 2, 112) + pino4(118, G + 2, 96) + cespo4(-12, 196, G + 4, 5, SEI.arancio) + albero4(22, 470, 36, SEI.arancio, G, 3) + albero4(82, 492, 28, SEI.crema, G, 9) + sasso4(160, G + 4, 22, 22)
    + albero4(434, 452, 35, SEI.arancio, G, 21) + muro4("mu4", PG, 258, 434, G - 108, Y + 4, 33) + pagoda4(350, G - 104) + albero4(262, 446, 33, SEI.arancio, G - 42, 14)
    + acqua4(206, 428, Y, G, 226, 172) + sasso4(214, G + 4, 13, 14) + ponte4(226, 172, G) + albero4(490, 484, 30, SEI.crema, G, 31) + cespo4(424, 800, G + 5, 17, SEI.arancio) + lanterna4(448, G) + casona4(540, G) + albero4(676, 470, 35, SEI.arancio, G, 41) + pino4(716, G + 2, 104) + albero4(756, 494, 27, SEI.crema, G, 51) + steccato4(640, 5, G));
  return t;
}
