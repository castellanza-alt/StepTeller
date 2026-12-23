// T-044, giro sobrio (William sulla P2: «Troppo estremo. Troppi colori e pochi dettagli»). Al massimo sei colori: carta, inchiostro, blu medio, rosso, arancio, sabbia.
// R1 cielo dello 04 e mondo della A; R2 la A con onde sobrie; R3 la P1 con meno colori e piu' dettaglio; R4 il mondo a forme, ma ricco.
const SEI = { crema: "#FBEBCF", notte: "#0C1C2E", medio: "#2F6690", rosso: "#D4180E", arancio: "#F09A36", sabbia: "#E8C89A" };
const cieloFondo = (f, sp) => { const d = -((sp % GIRO) + GIRO) % GIRO; return [0, 1].map(k => `<image href="${P}${f}.png" x="${n1(d + k * (GIRO - .3))}" y="0" width="${GIRO}" height="660" preserveAspectRatio="none"/>`).join(""); };
const cieloS = (f, contorno = 1, vel = .12) => (x, y, r, s = 0) => cieloFondo(f, s * vel) + `<circle cx="${x}" cy="${y}" r="${r + 4.6}" fill="${SEI.notte}"/><circle cx="${x}" cy="${y}" r="${r + 2.4}" fill="${SEI.crema}"/><circle cx="${x}" cy="${y}" r="${r - .3}" fill="${SEI.rosso}"/>`;
// di notte: inchiostro e blu scuriti, crema e sabbia del paesaggio nella luce della luna. Con crema, rosso e arancio (solo luci accese) restano sei colori
const BUIO3 = { notte: "#081420", medio: "#1D4265", luna: "#6F8DA8" };
const luna = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r + 5}" fill="${BUIO3.notte}"/><circle cx="${x}" cy="${y}" r="${r}" fill="${SEI.crema}"/><g fill="${BUIO3.luna}">${[[-.46, -.20, .15], [-.16, -.56, .09], [-.62, .18, .07], [.02, .02, .11]].map(([a, b, c]) => `<circle cx="${n1(x + a * r)}" cy="${n1(y + b * r)}" r="${n1(c * r)}"/>`).join("")}</g>`;
// il pannello calmo: carta, e solo le onde basse in fondo
const pannelloS = i => sotto(i, `<rect x="-10" y="560" width="420" height="300" fill="${SEI.crema}"/>`, 7);
const numeroS = (t, c, al) => (QN.celle ? cifreFerme : pieghe)(t, c, al, [[SEI.rosso, 12, 5, 6], [SEI.crema, 14.5, 0, 0], [SEI.notte, 1.4]]);
// ---- il mondo della R3 (mondo_r3.py): piani gia' resi a 3 pixel per punto, spostati solo di pixel interi. Per quadro: colline 1, viadotto 2, strada vicina 3. Cosi' i dettagli fini non sfarfallano
const PX = v => (Math.round(v * 3) / 3).toFixed(4), QUADRO = () => VELO * C.slo[1] / 54;                    // strada percorsa in un quadro
const mondoR3 = cart => i => {
  const g = (id, tr) => $(id).setAttribute("transform", tr), im = (n, x, w, h) => `<image href="${P}${cart}${n}.png" x="${PX(x)}" y="0" width="${PX(w)}" height="${PX(h)}"/>`, giro = (v, p) => ((v % p) + p) % p;
  if (!$("vic0")) {
    const riga = (n, tot, h, x0 = 0) => Array.from({ length: Math.ceil(tot / 400) }, (_, j) => im(`${n}-${j}`, x0 + j * 400, Math.min(400, tot - j * 400), h)).join("");
    $("monte").innerHTML = im("monte", 0, 908, 321); $("colline").innerHTML = [0, 1].map(k => riga("colline", 624, 1049 / 3, k * 624)).join("");
    $("lontano").innerHTML = `<g id="treno">${im("treno", 0, 305, 125 / 3)}</g><g id="lt">${[0, 1, 2, 3].map(k => im("viadotto", k * 154, 154, 262)).join("")}</g>`; $("medio").innerHTML = `<g id="vic0"></g>` + [0, 1].map(k => `<g transform="translate(${k * 2400},0)">${riga("vicino", 2400, 270)}</g>`).join("");
  }
  const f = i.q.mondo ?? Math.round(i.s / QUADRO()), y = i.y0;                                              // f: quadri di cammino. 0 = i 5.100 passi, ponte a sinistra e pagoda a destra
  g("monte", `translate(${PX(C.monte[0] - 4 - (i.via - .6) * 40)},${PX(C.monte[1] - 4)})`); g("colline", `translate(${PX(-giro(176 + f / 3, 624))},338)`);
  g("lontano", `translate(0,${PX(y - 262)})`); g("lt", `translate(${PX(-giro(40 + f * 2 / 3, 154))},0)`); g("treno", `translate(${PX(i.q.treno ?? -44)},9)`);
  g("medio", `translate(${PX(-giro(1143 + f, 2400))},${PX(y + 5 - 270)})`);
};
const SOBRIO = (nome, altro, arancio = SEI.arancio) => Object.assign({ nome, passo: 1, vivo: 1, scia: polvere, tratto: 1, grana: "", alone: SEI.crema, barra: SEI.notte, pannello: pannelloS, numero: numeroS, onde: (y, a, k, f, d) => flutti(y, a, k, f * .3, d * .35), nuvole: [[266, 262, .95, 3], [292, 176, .8, 8], [-60, 300, .8, 5]],
  tinte: { NERO: SEI.notte, CREMA: SEI.crema, ROSSO: SEI.rosso, ROSSO_S: SEI.rosso, BLU: SEI.notte, MEDIO: SEI.medio, SABBIA: SEI.sabbia, PELLE: SEI.crema, OMBRA: SEI.sabbia, GIALLO: SEI.crema, LUCE: SEI.crema, BIANCO: SEI.crema, CIFRE: SEI.rosso },
  per: { foglie: { ROSSO_S: SEI.rosso }, slo: { SABBIA: arancio }, davanti: { ROSSO_S: SEI.notte, SABBIA: SEI.crema }, onde: { BLU: SEI.medio, MEDIO: SEI.medio }, fine: { BLU: SEI.medio }, tondi: { ROSSO: SEI.medio }, strada: { BLU: SEI.medio } } }, altro);
Object.assign(STILI, {
  R1: SOBRIO("Cielo a colori, mondo sobrio", { cartella: "R1/", cielo: cieloS("pop/cielo") }, SEI.sabbia),
  R2: SOBRIO("Onde sobrie", { cartella: "R2/", cielo: cieloS("sobrio/cielo-R2") }),
  R3: SOBRIO("Ripulito, meno colori", { forme: 1, cielo: cieloS("sobrio/cielo-R3", 1, .06), mondoFisso: mondoR3("R3m/") }),
  R3N: Object.assign(SOBRIO("Di notte", { forme: 1, mondoFisso: mondoR3("R3m-notte/"), barra: SEI.crema, numero: (t, c, al) => (QN.celle ? cifreFerme : pieghe)(t, c, al, [[SEI.rosso, 12, 5, 6], [BUIO3.notte, 14.5, 0, 0], [SEI.crema, 1.4]]), cielo: (x, y, r, s = 0) => cieloFondo("sobrio/cielo-R3N", s * .06) + luna(x + 6, y - 24, 62),
    pannello: i => sotto(i, `<rect x="-10" y="560" width="420" height="300" fill="${BUIO3.notte}"/>`, 6, BUIO3.luna) }), {
    tinte: { NERO: BUIO3.notte, CREMA: SEI.crema, ROSSO: SEI.rosso, ROSSO_S: SEI.rosso, BLU: BUIO3.notte, MEDIO: BUIO3.medio, SABBIA: BUIO3.luna, PELLE: SEI.crema, OMBRA: BUIO3.luna, GIALLO: SEI.crema, LUCE: SEI.crema, BIANCO: SEI.crema, CIFRE: SEI.rosso },
    per: { foglie: { ROSSO_S: SEI.rosso }, slo: { SABBIA: SEI.arancio }, nuvole: { CREMA: BUIO3.medio, BLU: BUIO3.notte }, suolo: { CREMA: BUIO3.luna, SABBIA: BUIO3.medio, MEDIO: BUIO3.medio }, davanti: { ROSSO_S: BUIO3.notte, SABBIA: BUIO3.luna, CREMA: BUIO3.luna }, polvere: { CREMA: BUIO3.luna },
      onde: { BLU: BUIO3.medio, MEDIO: BUIO3.medio, CREMA: BUIO3.notte, NERO: BUIO3.luna }, numero: { NERO: SEI.crema, CREMA: BUIO3.notte }, strada: { NERO: SEI.crema, CREMA: BUIO3.medio, BLU: SEI.crema }, fine: { NERO: SEI.crema, CREMA: BUIO3.notte, PELLE: BUIO3.medio, BLU: BUIO3.medio }, tondi: { ROSSO: BUIO3.medio } } }),
  R4: SOBRIO("Disegnato ma ricco", { forme: 1, cielo: cieloS("sobrio/cielo-R4"), mondo: mondoR4 }),
});
