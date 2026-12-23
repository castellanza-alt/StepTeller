// T-044, giro sobrio (William sulla P2: «Troppo estremo. Troppi colori e pochi dettagli»). Al massimo sei colori: carta, inchiostro, blu medio, rosso, arancio, sabbia.
// R1 cielo dello 04 e mondo della A; R2 la A con onde sobrie; R3 la P1 con meno colori e piu' dettaglio; R4 il mondo a forme, ma ricco.
const SEI = { crema: "#FBEBCF", notte: "#0C1C2E", medio: "#2F6690", rosso: "#D4180E", arancio: "#F09A36", sabbia: "#E8C89A" };
const cieloS = (f, contorno = 1) => (x, y, r, s = 0) => { const d = -(((s * .12) % GIRO) + GIRO) % GIRO; return [0, 1].map(k => `<image href="${P}${f}.png" x="${n1(d + k * (GIRO - .3))}" y="0" width="${GIRO}" height="660" preserveAspectRatio="none"/>`).join("") + `<circle cx="${x}" cy="${y}" r="${r + 4.6}" fill="${SEI.notte}"/><circle cx="${x}" cy="${y}" r="${r + 2.4}" fill="${SEI.crema}"/><circle cx="${x}" cy="${y}" r="${r - .3}" fill="${SEI.rosso}"/>`; };
// il pannello calmo: carta, e solo le onde basse in fondo
const pannelloS = i => sotto(i, `<rect x="-10" y="560" width="420" height="300" fill="${SEI.crema}"/>`, 7);
const numeroS = (t, c, al) => (QN.celle ? cifreFerme : pieghe)(t, c, al, [[SEI.rosso, 12, 5, 6], [SEI.crema, 14.5, 0, 0], [SEI.notte, 1.4]]);
const SOBRIO = (nome, altro, arancio = SEI.arancio) => Object.assign({ nome, passo: 1, vivo: 1, scia: polvere, tratto: 1, grana: "", alone: SEI.crema, barra: SEI.notte, pannello: pannelloS, numero: numeroS, onde: (y, a, k, f, d) => flutti(y, a, k, f * .3, d * .35), nuvole: [[266, 262, .95, 3], [292, 176, .8, 8], [-60, 300, .8, 5]],
  tinte: { NERO: SEI.notte, CREMA: SEI.crema, ROSSO: SEI.rosso, ROSSO_S: SEI.rosso, BLU: SEI.notte, MEDIO: SEI.medio, SABBIA: SEI.sabbia, PELLE: SEI.crema, OMBRA: SEI.sabbia, GIALLO: SEI.crema, LUCE: SEI.crema, BIANCO: SEI.crema, CIFRE: SEI.rosso },
  per: { foglie: { ROSSO_S: SEI.rosso }, slo: { SABBIA: arancio }, davanti: { ROSSO_S: SEI.notte, SABBIA: SEI.crema }, onde: { BLU: SEI.medio, MEDIO: SEI.medio }, fine: { BLU: SEI.medio }, tondi: { ROSSO: SEI.medio }, strada: { BLU: SEI.medio } } }, altro);
Object.assign(STILI, {
  R1: SOBRIO("Cielo a colori, mondo sobrio", { cartella: "R1/", cielo: cieloS("pop/cielo") }, SEI.sabbia),
  R2: SOBRIO("Onde sobrie", { cartella: "R2/", cielo: cieloS("sobrio/cielo-R2") }),
  R3: SOBRIO("Ripulito, meno colori", { cartella: "R3/", cielo: cieloS("sobrio/cielo-R3") }),
  R4: SOBRIO("Disegnato ma ricco", { forme: 1, cielo: cieloS("sobrio/cielo-R4"), mondo: mondoR4 }),
});
