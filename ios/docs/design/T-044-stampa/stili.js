// T-044: i nove stili di William sulla stessa Home (la B). Ogni stile e' un foglio: colori strato per strato, fondo, numero, targhe. Pezzi e testi non cambiano.
const IMG = (st, f) => `<image href="${P}${st}/${f}.jpg" width="393" height="852" preserveAspectRatio="none"/>`;
const sotto = (i, dentro, sp = 9, col = NERO) => `<clipPath id="cpan"><path d="M-10,${i.L0 + 2} L403,${n1(i.L1)} V862 H-10 Z"/></clipPath><g clip-path="url(#cpan)">${dentro}</g>` + (sp ? `<path d="M-10,${i.L0 - 1} L403,${n1(i.L1 - 1)}" stroke="${col}" stroke-width="${sp}"/>` : "");
const ruvido = (id, f, k, alone = "", seme = 3) => `<filter id="${id}" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency="${f}" numOctaves="2" seed="${seme}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="${k}" xChannelSelector="R" yChannelSelector="G" result="r"/>${alone ? `<feMorphology in="r" operator="dilate" radius="2.4" result="d"/><feGaussianBlur in="d" stdDeviation=".5" result="d2"/><feFlood flood-color="${alone}"/><feComposite in2="d2" operator="in" result="c"/><feMerge><feMergeNode in="c"/><feMergeNode in="r"/></feMerge>` : ""}</filter>`;
const forma = (x, y, w, h) => `M${n1(x + h * .22)},${y} H${n1(x + w + h * .22)} L${n1(x + w)},${y + h} H${x} Z`;
// 01: le piste del circuito. Vanno per conto loro, non partono dal sole
function piste(seme, n, x0, y0, x1, y1, passo = 11) {
  const r = sorte(seme), D = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]]; let a = "", b = "";
  for (let i = 0; i < n; i++) { let x = Math.round((x0 + r() * (x1 - x0)) / passo) * passo, y = Math.round((y0 + r() * (y1 - y0)) / passo) * passo, d = 2 * Math.floor(r() * 4), p = `M${x},${y}`; b += `<circle cx="${x}" cy="${y}" r="2.1"/>`; for (let j = 0; j < 3 + 3 * r(); j++) { const l = (1 + Math.floor(r() * (d % 2 ? 2 : 6))) * passo; x += D[d][0] * l; y += D[d][1] * l; p += `L${x},${y}`; d = (d + (r() < .5 ? 1 : 7)) % 8; } a += p; b += `<circle cx="${x}" cy="${y}" r="2.1"/>`; } return [a, b];
}
// 05: linee di velocita' verso dove va Slo: il punto e' lontano, fuori dallo schermo, sulla direzione della salita. Quasi parallele, e mai dal sole
const META = [900, 344];
function cuneo(seme, n, r0, r1, sp, col, a0 = 95, a1 = 265) { const r = sorte(seme); let s = ""; for (let i = 0; i < n; i++) { const a = rad(a0 + (a1 - a0) * (i + r()) / n), d = r0 + (r1 - r0) * r() * r(), e = rad(sp * (.25 + r())), q = (R, g) => n1(META[0] + R * Math.cos(g)) + "," + n1(META[1] + R * Math.sin(g)); s += `M${q(d, a)} L${q(1250, a - e)} L${q(1250, a + e)} Z `; } return `<path d="${s}" fill="${col}"/>`; }
const pieghe = (t, c, al, strati) => strati.map(([col, sp, dx = 0, dy = 0]) => testo(dx, dy, t, c, col, `${sp ? `stroke="${col}" stroke-width="${sp}" stroke-linejoin="round"` : ""} ${al}`)).join("");

const notte = o => Object.assign({}, o, { nome: "Noir, di notte", cielo: (x, y, r) => { const g = sorte(12); let s = ""; for (let i = 0; i < 70; i++) { const q = g(); s += `<circle cx="${n1(400 * g())}" cy="${n1(60 + 300 * g())}" r="${n1(.7 + 1.5 * q * q)}"/>`; } return `<rect width="393" height="720" fill="#090707"/><g fill="#F6EBD6">${s}</g><circle cx="${x + 6}" cy="${y - 28}" r="46" fill="#F6EBD6"/><g fill="#D8C9B0"><circle cx="${x - 10}" cy="${y - 40}" r="8"/><circle cx="${x + 18}" cy="${y - 18}" r="11"/><circle cx="${x + 22}" cy="${y - 52}" r="5"/></g>`; }, velo: 0 });
const STILI = {
  "01": {
    nome: "Cyber ukiyo-e", cartella: "01/", grana: "", barra: "#E6FAF5", alone: "#57E6E4", filtroSlo: "neon",
    tinte: { NERO: "#04101E", CREMA: "#D8F5F0", ROSSO: "#FF4F58", ROSSO_S: "#B52A48", BLU: "#0A2A40", MEDIO: "#12607A", SABBIA: "#A9D9D6", PELLE: "#EAF8F4", OMBRA: "#9CCBD0", LUCE: "#FFB9B4" },
    per: { nuvole: { BLU: "#3FB9C2", CREMA: "#0A2C43" }, suolo: { CREMA: "#0D3A52", SABBIA: "#082338", BLU: "#051829", MEDIO: "#0B3048", NERO: "#49CFD4" }, polvere: { NERO: "#49CFD4", CREMA: "#0A2C43" }, davanti: { MEDIO: "#0F5A70", CREMA: "#1B7F95", SABBIA: "#0D3A52", ROSSO: "#C8364E" }, titoli: { ROSSO: "#D42F45" }, fumetto: { CIFRE: "#B8202F" }, numero: { NERO: "#F2FFFC", CREMA: "#04101E" }, strada: { NERO: "#57E6E4", CREMA: "#0B3048", BLU: "#57E6E4" }, fine: { NERO: "#BDF6F1", CREMA: "#0B3048", PELLE: "#0B3048", BLU: "#12607A" }, testina: { CREMA: "#EAF8F4" }, tondi: { ROSSO: "#2E9DB0" } },
    defs: () => `<linearGradient id="cie" x2="0" y2="1"><stop stop-color="#051222"/><stop offset=".55" stop-color="#0A3049"/><stop offset="1" stop-color="#0E4A63"/></linearGradient><linearGradient id="sol" x2="0" y2="1"><stop stop-color="#FF4F58"/><stop offset="1" stop-color="#B9294F"/></linearGradient><filter id="lume" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9"/></filter><filter id="lumino" x="-20%" y="-30%" width="140%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="neon" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="1.7" result="d"/><feFlood flood-color="#7DF3EF"/><feComposite in2="d" operator="in" result="c"/><feGaussianBlur in="c" stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`,
    cielo: (x, y, r) => { const [a, b] = piste(21, 34, -10, 0, 400, 430), [c, d] = piste(5, 16, x - r, y - r, x + r, y + r, 12); return `<rect width="393" height="720" fill="url(#cie)"/><g stroke="#2E9DB0" stroke-width="1.5" fill="none" opacity=".55"><path d="${a}"/><g fill="#2E9DB0" stroke="none">${b}</g></g><circle cx="${x}" cy="${y}" r="${r}" fill="#FF4F58" filter="url(#lume)" opacity=".75"/><circle cx="${x}" cy="${y}" r="${r}" fill="url(#sol)" stroke="#FF9C97" stroke-width="2.4"/><g clip-path="url(#tsole)" stroke="#7A1636" stroke-width="2" fill="none" opacity=".75"><path d="${c}"/><g fill="#7A1636" stroke="none">${d}</g></g>`; },
    pannello: i => { const [a, b] = piste(8, 30, -10, 600, 400, 850); return sotto(i, `<rect y="500" width="393" height="352" fill="#061729"/><g stroke="#12607A" stroke-width="1.5" fill="none" opacity=".6"><path d="${a}"/><g fill="#12607A" stroke="none">${b}</g></g>`, 5, "#57E6E4"); },
    numero: (t, c, al) => `<g filter="url(#lumino)" opacity=".8">${testo(0, 0, t, c, "#2EC4C9", `stroke="#2EC4C9" stroke-width="7" ${al}`)}</g>` + pieghe(t, c, al, [["#FF4F58", 5, 6, 7], ["#04101E", 11], ["#F2FFFC", 1.5]]),
    targa: (x, y, w, h, col, dentro, sp, om) => { const d = forma(x, y, w, h), s = col == ROSSO; return `<path d="${d}" fill="${s ? "#FF4F58" : "#57E6E4"}" filter="url(#lumino)" opacity=".7"/><path d="${d}" fill="${col}" stroke="#04101E" stroke-width="${sp + 1.6}" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${s ? "#FFB9B4" : "#57E6E4"}" stroke-width="1.6" stroke-linejoin="round"/>` + dentro; },
  },
  "02": {
    nome: "Sumi-e a pennello", cartella: "02/", grana: "", alone: "#F7F0E2", filtroSlo: "china", filtroStrada: "china", nuvole: 0,
    tinte: { NERO: "#16151A", CREMA: "#F7F0E2", ROSSO: "#D6281A", ROSSO_S: "#A01A10", BLU: "#4A484C", MEDIO: "#B9B2A4", SABBIA: "#D9D1C0", PELLE: "#FCF8EE", OMBRA: "#D2CABB", LUCE: "#EE7A6A", TRAMA: "no" },
    per: { polvere: { NERO: "#B9B2A4" }, davanti: { ROSSO: "#D6281A", MEDIO: "#16151A", CREMA: "#4A484C", SABBIA: "#4A484C" }, suolo: { BLU: "#D9D1C0", MEDIO: "#C9C1B0", CREMA: "#F7F0E2" } },
    defs: () => ruvido("china", ".05", 4.5, "#F7F0E2") + ruvido("orlino", ".07 .12", 5, "", 8) + `<filter id="secco" x="-6%" y="-12%" width="112%" height="124%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G" result="r"/><feTurbulence type="fractalNoise" baseFrequency=".010 .30" numOctaves="2" seed="11" result="s"/><feColorMatrix in="s" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -11 8.05" result="m"/><feComposite in="r" in2="m" operator="in"/></filter>`,
    cielo: () => IMG("02", "cielo"),
    suolo: i => `<g filter="url(#orlino)" transform="translate(0,${n1(i.y0)}) skewY(${i.A})">${selciato(i.s)}</g>`,
    pannello: i => sotto(i, IMG("02", "pannello"), 0) + `<path d="M-14,${i.L0 + 2} Q150,${n1(i.L0 - 36)} 408,${n1(i.L1 - 5)} L408,${n1(i.L1 + 5)} Q170,${n1(i.L0 - 18)} -14,${i.L0 + 9} Z" fill="${NERO}" filter="url(#orlino)"/>`,
    numero: (t, c, al) => testo(0, 0, t, c, "#F7F0E2", `stroke="#F7F0E2" stroke-width="12" stroke-linejoin="round" ${al}`) + `<g filter="url(#secco)">${testo(0, 0, t, c, NERO, `stroke="${NERO}" stroke-width="3" stroke-linejoin="round" ${al}`)}</g>`,
    targa: (x, y, w, h, col, dentro, sp) => { const d = forma(x, y, w, h); return `<g filter="url(#orlino)"><path d="${d}" fill="${NERO}" stroke="${NERO}" stroke-width="${sp + 2}" transform="translate(3,4)"/><path d="${d}" fill="${col}" stroke="${NERO}" stroke-width="${sp}"/></g>` + dentro; },
  },
  "03": {
    nome: "Street graffiti", cartella: "03/", grana: "", alone: "#F6F0E3", raggio: 4,
    tinte: { NERO: "#121519", CREMA: "#F3ECDD", ROSSO: "#E2231A", ROSSO_S: "#A8140D", BLU: "#2A3A47", MEDIO: "#5D7482", SABBIA: "#CFC6B4", PELLE: "#FBF6EA", OMBRA: "#D6CCBC", TRAMA: "spray" },
    per: { nuvole: { BLU: "#121519", CREMA: "#E4DDCE" } },
    defs: () => ruvido("bombola", ".9", 5),
    cielo: () => IMG("03", "cielo"),
    pannello: i => sotto(i, IMG("03", "pannello"), 10),
    numero: (t, c, al, w) => { const r = sorte(6); let k = ""; for (const [u, l] of [[.07, 30], [.13, 17], [.36, 24], [.55, 38], [.60, 15], [.80, 21], [.93, 34]]) k += `<path d="M${n1(u * w)},-10 V${l}" stroke="${NERO}" stroke-width="${n1(3.4 + 2.6 * r())}" stroke-linecap="round"/><circle cx="${n1(u * w)}" cy="${l}" r="${n1(2.6 + 1.2 * r())}" fill="${NERO}"/>`; return `<g filter="url(#bombola)">${testo(7, 7, t, c, ROSSO, `stroke="${ROSSO}" stroke-width="13" stroke-linejoin="round" ${al}`)}</g>` + pieghe(t, c, al, [["#FBF6EA", 9]]) + k + pieghe(t, c, al, [[NERO, 2.4]]); },
    targa: (x, y, w, h, col, dentro, sp, om) => { const d = forma(x, y, w, h); return `<path d="${d}" fill="${NERO}" opacity=".45" stroke="${NERO}" stroke-width="7" transform="translate(4,6)" filter="url(#bombola)"/><path d="${d}" fill="#FBF6EA" stroke="#FBF6EA" stroke-width="${sp + 6}" stroke-linejoin="round"/><path d="${d}" fill="${col}" stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round"/>` + dentro; },
  },
  "04": {
    nome: "Pop psichedelico", cartella: "04/", grana: "", alone: "#FFF0D2",
    tinte: { NERO: "#1C0F3A", CREMA: "#FFF0D2", ROSSO: "#E61B10", ROSSO_S: "#A81240", BLU: "#3F63B0", MEDIO: "#8E6BB8", SABBIA: "#F7B45A", PELLE: "#FFF8E8", OMBRA: "#F3BFA6", LUCE: "#FF9C8A" },
    per: { nuvole: { BLU: "#1C0F3A", CREMA: "#FFF8E8" }, suolo: { SABBIA: "#F7B45A", BLU: "#7A2B73", MEDIO: "#E8543F" }, davanti: { MEDIO: "#3F63B0", CREMA: "#F7B45A", SABBIA: "#E98BA0" }, tondi: { ROSSO: "#8E6BB8" } },
    cielo: () => IMG("04", "cielo"), pannello: i => sotto(i, IMG("04", "pannello"), 9),
    numero: (t, c, al) => pieghe(t, c, al, [["#1C0F3A", 29, 2, 3], ["#3F63B0", 24, 2, 3], ["#F7B45A", 17, 1, 2], ["#E8543F", 11, 0, 1], ["#FFF8E8", 5.5], ["#1C0F3A", 1]]),
    targa: (x, y, w, h, col, dentro, sp, om) => { const d = forma(x, y, w, h), g = (c, k) => `<path d="${d}" fill="${c}" stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round" transform="translate(${n1(om[0] * k)},${n1(om[1] * k)})"/>`; return g("#3F63B0", 1.35) + g("#F7B45A", .7) + g(col, 0) + dentro; },
  },
  "05": {
    nome: "Shonen impact", cartella: "05/", barra: "#FFF9EC", alone: "#FDF3DF", raggio: 3.4, filtroStrada: "alone",
    tinte: { CREMA: "#FDF3DF", PELLE: "#FFF9EC", TRAMA: "tratti", OMBRA: "#E9D3B4" },
    per: { nuvole: { BLU: "#090707" }, suolo: { BLU: "#090707", MEDIO: "#2A2624", SABBIA: "#D8C7A6" }, davanti: { MEDIO: "#090707", SABBIA: "#FDF3DF" }, tondi: { ROSSO: "#090707" } },
    cielo: (x, y, r) => `<rect width="393" height="720" fill="${ROSSO}"/>${cuneo(4, 15, 420, 860, .55, "#FF5A45", 176, 206)}${cuneo(9, 24, 470, 900, .42, NERO, 174, 207)}<circle cx="${x}" cy="${y}" r="${r}" fill="${CREMA}" stroke="${NERO}" stroke-width="5"/>`,
    pannello: i => sotto(i, `<rect y="500" width="393" height="352" fill="${ROSSO}"/>${cuneo(3, 13, 480, 820, .6, "#B3130B", 146, 172)}${cuneo(12, 19, 500, 880, .42, NERO, 146, 172)}`, 11),
    numero: (t, c, al) => pieghe(t, c, al, [[NERO, 17, 6, 8], [NERO, 20], [CREMA, 13], [NERO, 2.4]]),
  },
  "06": {
    nome: "Mecha industriale", cartella: "06/", grana: "", alone: "#E6EAEA",
    tinte: { NERO: "#14181B", CREMA: "#D9DFE0", ROSSO: "#C8301F", ROSSO_S: "#8A2015", BLU: "#39434A", MEDIO: "#6A767C", SABBIA: "#9AA5A9", PELLE: "#F1F3F1", OMBRA: "#B4BEC1", GIALLO: "#F2B632", LUCE: "#EE8372", TRAMA: "no" },
    per: { nuvole: { CREMA: "#C6CED0", BLU: "#39434A" }, suolo: { CREMA: "#AEB8BB", SABBIA: "#7F8B90" }, davanti: { ROSSO: "#8A4A2A" }, tondi: { ROSSO: "#6A767C" } },
    defs: () => `<linearGradient id="ferro" x2="0" y2="1"><stop stop-color="#F7F8F7"/><stop offset=".48" stop-color="#DDE3E3"/><stop offset=".52" stop-color="#CBD3D4"/><stop offset="1" stop-color="#E9EDEC"/></linearGradient><linearGradient id="smalto" x2="0" y2="1"><stop stop-color="#D63A28"/><stop offset="1" stop-color="#A92416"/></linearGradient>`,
    guscio: () => [[-52, -37], [-54, -11], [-33, 1], [-16, -10], [-15, -36], [-30, -47]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="4.6" fill="#14181B"/><circle cx="${x - .6}" cy="${y - .6}" r="2.6" fill="#B4BEC1"/>`).join(""),
    cielo: () => IMG("06", "cielo"), pannello: i => sotto(i, IMG("06", "pannello"), 9),
    numero: (t, c, al, w) => { let x = 0, m = ""; [...t].forEach(z => { const l = largo(z, c) + c * .012; if ("0689".includes(z)) m += `<rect x="${n1(x + l / 2 - 2.6)}" y="${n1(-c)}" width="5.2" height="${n1(c * 1.1)}" fill="#000"/>`; x += l; }); return `<mask id="stampo" maskUnits="userSpaceOnUse" x="-20" y="${n1(-c * 1.1)}" width="${n1(w + 60)}" height="${n1(c * 1.4)}"><rect x="-20" y="${n1(-c * 1.1)}" width="${n1(w + 60)}" height="${n1(c * 1.4)}" fill="#fff"/>${m}</mask><g mask="url(#stampo)">${pieghe(t, c, al, [["#FFFFFF", 2.4, 2.6, 3], ["#4B565C", 2.4, -1.8, -2], ["#14181B", 1.6]])}</g>`; },
    targa: (x, y, w, h, col, dentro, sp) => { const d = forma(x, y, w, h), v = (a, b) => h < 32 ? "" : `<circle cx="${n1(a)}" cy="${n1(b)}" r="2.7" fill="#14181B"/><circle cx="${n1(a - .5)}" cy="${n1(b - .5)}" r="1.5" fill="#B4BEC1"/>`; return `<path d="${d}" fill="${NERO}" stroke="${NERO}" stroke-width="${sp}" transform="translate(4,5)"/><path d="${d}" fill="url(#${col == ROSSO ? "smalto" : "ferro"})" stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round"/>${v(x + h * .22 + 6, y + 7)}${v(x + w - 1, y + h - 7)}${v(x + 8, y + h - 7)}${v(x + w + h * .22 - 8, y + 7)}` + dentro; },
  },
  "07": {
    nome: "Noir a inchiostro", cartella: "07/", grana: "", barra: "#F6EBD6", alone: "#F6EBD6", raggio: 2.2,
    tinte: { CREMA: "#F6EBD6", PELLE: "#FDF6E8", TRAMA: "tratti", OMBRA: "#D8C9B0", SABBIA: "#E6D5B4" },
    per: { nuvole: { BLU: "#F6EBD6", CREMA: "#090707" }, suolo: { CREMA: "#090707", SABBIA: "#090707", BLU: "#090707", MEDIO: "#26221F", NERO: "#F6EBD6" }, polvere: { NERO: "#F6EBD6", CREMA: "#090707" }, davanti: { MEDIO: "#F6EBD6", CREMA: "#D8C9B0", SABBIA: "#D8C9B0" }, titoli: { NERO: "#090707" }, numero: { NERO: "#F6EBD6", CREMA: "#090707" }, strada: { NERO: "#F6EBD6", CREMA: "#090707", BLU: "#F6EBD6" }, fine: { NERO: "#F6EBD6", CREMA: "#090707", PELLE: "#090707", BLU: "#090707" } },
    cielo: (x, y, r) => { const g = sorte(3); let s = ""; for (let i = 0; i < 5; i++) s += scheggia(x - r + 150 * g(), y - r * .8 + 130 * g(), 40 + 60 * g(), 1.6 + 2 * g(), "#090707", -38); return `<rect width="393" height="720" fill="#090707"/><circle cx="${x}" cy="${y}" r="${r}" fill="${ROSSO}"/><g clip-path="url(#tsole)">${s}</g>`; },
    pannello: i => { const g = sorte(17); let s = ""; for (let k = 0; k < 60; k++) { const x = 300 + 110 * g(), y = 690 + 170 * g(); s += scheggia(x, y, 16 + 40 * g(), 1.4, "#F6EBD6", -38); } return sotto(i, `<rect y="500" width="393" height="352" fill="#090707"/><g opacity=".5">${s}</g>`, 4, "#F6EBD6"); },
    velo: i => { const g = sorte(41); let a = "", b = ""; for (let k = 0; k < 120; k++) { const x = -60 + 520 * g(), y = 40 + 600 * g(), l = 14 + 44 * g(); if (y + l > i.L0 + x * tan(i.A) - 60) continue; const d = `M${n1(x)},${n1(y)}l${n1(-l * .34)},${n1(l)}`; g() < .35 ? b += d : a += d; } return `<path d="${a}" stroke="#F6EBD6" stroke-width="1" opacity=".55"/><path d="${b}" stroke="#F6EBD6" stroke-width="1.7" opacity=".8" stroke-linecap="round"/>`; },
    numero: (t, c, al) => pieghe(t, c, al, [[ROSSO, 5, 6, 7], ["#090707", 10], ["#F6EBD6", 2]]),
    targa: (x, y, w, h, col, dentro, sp, om) => { const d = forma(x, y, w, h); return `<path d="${d}" fill="#090707" stroke="#090707" stroke-width="${sp + 6}" stroke-linejoin="round"/><path d="${d}" fill="${col}" stroke="${col}" stroke-width="1.5" stroke-linejoin="round"/>` + dentro; },
  },
  "08": {
    nome: "Geometrico costruttivista", grana: undefined, alone: "#FAE8C9", nuvole: 0, barra: "#FAE8C9",
    tinte: { NERO: "#0A1D2B", BLU: "#0F3A58", MEDIO: "#2C6A8C", TRAMA: "no" },
    per: { polvere: { NERO: "#FAE8C9" } },
    cielo: (x, y, r) => `<rect width="393" height="720" fill="${CREMA}"/><path d="M-10,60 H196 L-10,402 Z" fill="${ROSSO}"/><path d="M196,60 H232 L-10,462 V402 Z" fill="${SABBIA}"/><path d="M403,60 V330 L330,210 Z" fill="${SABBIA}"/><path d="M-10,-10 H403 V64 L-10,142 Z" fill="${BLU}"/><path d="M-10,142 L403,64 V72 L-10,152 Z" fill="${MEDIO}"/><circle cx="${x}" cy="${y}" r="${r}" fill="${ROSSO}"/>`,
    mondo: i => {
      const p = (d, c) => `<path d="${d}" fill="${c}"/>`, D = "#0A1D2B", T = "#C9A877"; let s = "";
      s += p("M60,470 L268,206 L340,206 L403,268 V520 H60 Z", BLU) + p("M304,206 L340,206 L403,268 V520 H330 Z", D) + p("M304,206 L352,520 H250 Z", MEDIO) + p("M268,206 H340 L366,232 L340,262 L324,238 L304,276 L286,240 L262,268 L236,247 Z", CREMA) + p("M304,206 H340 L366,232 L340,262 L324,238 L304,276 Z", SABBIA);
      s += p("M-10,452 L403,384 V640 H-10 Z", MEDIO) + p("M-10,520 L150,420 L300,640 H-10 Z", BLU);                       // colline
      const y = x => 440 - x * .167; let a = p(`M-10,${y(-10)} L403,${y(403)} V${y(403) + 20} L-10,${y(-10) + 20} Z`, CREMA) + p(`M-10,${y(-10) + 20} L403,${y(403) + 20} V${y(403) + 27} L-10,${y(-10) + 27} Z`, ROSSO);   // viadotto
      for (let x = -40; x < 170; x += 86) a += p(`M${x},${y(x) + 26} H${x + 86} V640 H${x} Z M${x + 13},640 V${y(x) + 84} A30,30 0 0 1 ${x + 73},${y(x) + 72} V640 Z`, x % 172 ? CREMA : SABBIA).replace("<path", '<path fill-rule="evenodd"');
      let tr = ""; for (let k = 0; k < 3; k++) { const x = -112 + k * 62; tr += `<g transform="translate(${x},${n1(y(x) - 25)}) skewY(-9.5)"><rect width="59" height="24" fill="${ROSSO}"/><rect y="5" width="59" height="9" fill="${CREMA}"/><path d="M6,5 h9 v9 h-9 Z M20,5 h9 v9 h-9 Z M34,5 h9 v9 h-9 Z M48,5 h7 v9 h-7 Z" fill="${D}"/></g>`; } s += tr + a;
      s += p("M-10,640 V520 L30,480 L70,560 L104,640 Z", D) + `<path d="M-30,566 A92,92 0 0 1 112,540" fill="none" stroke="${ROSSO}" stroke-width="15"/><path d="M-30,540 A104,104 0 0 1 116,514" fill="none" stroke="${ROSSO}" stroke-width="5"/>` + [-6, 18, 42, 66, 90].map(x => p(`M${x},${516 + Math.abs(x - 42) * .12} h5 v30 h-5 Z`, ROSSO)).join("");                                     // ponte
      s += p("M190,640 L250,470 L310,500 L403,430 V640 Z", BLU) + p("M250,470 L310,500 L286,640 H226 Z", D) + p("M310,500 L403,430 V640 H286 Z", T) + p("M403,430 V640 H350 Z", SABBIA);                // rupe
      s += [[222, 540, 30, MEDIO], [262, 492, 26, BLU], [246, 566, 26, D], [292, 452, 25, MEDIO], [318, 486, 22, BLU], [206, 588, 24, BLU]].map(([x, z, r, c]) => `<circle cx="${x}" cy="${z}" r="${r}" fill="${c}"/><path d="M${x},${z - r} A${r},${r} 0 0 1 ${x},${z + r} Z" fill="${c == D ? BLU : c == BLU ? MEDIO : SABBIA}"/>`).join("");       // alberi
      const pg = (x, z, k) => { let g = p("M-3,-150 H3 V-116 H-3 Z", D); [[-118, 26, 40], [-80, 32, 52], [-40, 38, 64]].forEach(([b, w, t]) => { g += p(`M${-w / 2},${b} H${w / 2} V${b + 40} H${-w / 2} Z`, ROSSO) + p(`M0,${b} H${w / 2} V${b + 40} H0 Z`, "#B3130B") + p(`M${-t / 2 - 7},${b + 8} L${-t / 4},${b - 9} H${t / 4} L${t / 2 + 7},${b + 8} Z`, D) + p(`M${-w / 2 + 6},${b + 16} h7 v14 h-7 Z M${w / 2 - 13},${b + 16} h7 v14 h-7 Z`, CREMA); }); return `<g transform="translate(${x},${z}) scale(${k})">${g}</g>`; };
      s += pg(352, 452, .92);
      for (let k = 0; k < 6; k++) { const x = 236 + k * 30, z = 590 - k * 17; s += p(`M${x},${z - 26} h7 v36 h-7 Z`, ROSSO); } s += p("M232,572 L403,476 V484 L232,580 Z M232,586 L403,490 V496 L232,592 Z", ROSSO);          // parapetto
      s += p("M176,640 V592 L186,560 H204 L214,592 V640 Z", SABBIA) + p("M195,560 H204 L214,592 V640 H195 Z", T) + p("M180,560 V538 H210 V560 Z", "#F4C53A") + p("M172,538 L186,524 H204 L218,538 Z", D); return s;       // lanterna
    },
    suolo: i => { let s = ""; for (let k = -1; k < 8; k++) s += `<path d="M${k * 62 - (i.s % 62)},0 h31 l-12,26 h-31 Z" fill="${SABBIA}"/>`; return `<g transform="translate(0,${n1(i.y0)}) skewY(${i.A})"><rect x="-10" width="420" height="26" fill="${CREMA}"/>${s}<rect x="-10" y="26" width="420" height="40" fill="${NERO}"/></g>`; },
    ciuffi: i => { let s = ""; for (let k = 0; k < 6; k++) { const x = 26 + k * 74, c = [ROSSO, MEDIO, SABBIA][k % 3]; s += `<path d="M${x - 17},58 L${x - 9},31 L${x},58 Z" fill="${c}"/><path d="M${x - 8},58 L${x + 3},22 L${x + 14},58 Z" fill="${[MEDIO, SABBIA, ROSSO][k % 3]}"/>`; } return `<g transform="translate(0,${n1(i.y0)}) skewY(${i.A})">${s}</g>`; },
    pannello: i => sotto(i, `<rect y="500" width="393" height="352" fill="${CREMA}"/><path d="M403,640 V862 H300 Z" fill="${SABBIA}"/><path d="M403,740 V862 H338 Z" fill="${MEDIO}"/><path d="M-10,700 V800 L22,690 Z" fill="${ROSSO}"/>`, 0),
    numero: (t, c, al) => pieghe(t, c, al, [[ROSSO, 1, 7, 6], [CREMA, 6], [NERO, 1]]),
    targa: (x, y, w, h, col, dentro, sp, om) => { const d = forma(x, y, w, h); return `<path d="${d}" fill="${col == ROSSO ? NERO : ROSSO}" transform="translate(${om[0] + 1},${om[1] + 1})"/><path d="${d}" fill="${col}" stroke="${NERO}" stroke-width="2.2"/>` + dentro; },
  },
  "09": {
    nome: "Risograph glitch", cartella: "09/", grana: "", alone: "#F8F2EA", barra: "#1B2F66",
    tinte: { NERO: "#1B2F66", CREMA: "#F8F2EA", ROSSO: "#FF4B5C", ROSSO_S: "#CF2C49", BLU: "#22407F", MEDIO: "#4FB9C0", SABBIA: "#FFC2B5", PELLE: "#FFFCF7", OMBRA: "#F6CFC8", LUCE: "#FFB3B8", CIFRE: "#C81F3C" },
    per: { titoli: { ROSSO: "#DD2C48" }, davanti: { SABBIA: "#4FD0C0" }, tondi: { ROSSO: "#4FD0C0" } },
    cielo: () => IMG("09", "cielo"), pannello: i => sotto(i, IMG("09", "pannello"), 8),
    velo: () => [[176, 7, 22], [189, 3, -30], [262, 5, -18], [318, 12, 16], [334, 4, -26], [452, 6, 20], [463, 3, -34], [548, 5, 24]].map(([y, h, dx], k) => `<clipPath id="gl${k}"><rect y="${y}" width="393" height="${h}"/></clipPath><g clip-path="url(#gl${k})"><use href="#mondoG" x="${dx}"/><rect x="${dx > 0 ? 0 : 393 + dx}" y="${y}" width="${Math.abs(dx)}" height="${h}" fill="${k % 2 ? "#4FD0C0" : "#FF4B5C"}"/></g>`).join("") + `<g style="mix-blend-mode:multiply">` + [[8, 150, 40, 3], [330, 172, 52, 2.4], [0, 340, 34, 3], [352, 352, 41, 3], [6, 470, 26, 2.4], [300, 458, 60, 2]].map(([x, y, w, h], k) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${k % 2 ? "#4FD0C0" : "#FF4B5C"}"/>`).join("") + `</g>`,
    numero: (t, c, al) => { const g = (col, dx, dy) => `<g style="mix-blend-mode:multiply">${testo(dx, dy, t, c, col, `stroke="${col}" stroke-width="2" ${al}`)}</g>`; return testo(0, 0, t, c, "#F8F2EA", `stroke="#F8F2EA" stroke-width="13" stroke-linejoin="round" ${al}`) + g("#4FD0C0", -5, -3) + g("#FF4B5C", 6, 4) + testo(0, 0, t, c, "#1B2F66", `stroke="#1B2F66" stroke-width="1.6" ${al}`); },
    targa: (x, y, w, h, col, dentro, sp, om) => { const d = forma(x, y, w, h), f = (c, a, b) => `<path d="${d}" fill="${c}" style="mix-blend-mode:multiply" transform="translate(${a},${b})"/>`; return f("#4FD0C0", -4, -3) + f("#FF4B5C", 5, 5) + `<path d="${d}" fill="${col}" stroke="${NERO}" stroke-width="${sp}" stroke-linejoin="round"/>` + dentro; },
  },
};
STILI["07N"] = notte(STILI["07"]);
