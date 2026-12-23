// T-044: il video della B, 7,5 secondi. Da 4.180 a 5.100 passi; l'ultimo quadro e' il fermo.
const DUR = 7.5, PASSO = 4 * 36 * 1.1, T1 = 2.3, T2 = 4.7, FINE = 6.7;
const passiA = t => t < T1 ? lerp(4180, 4250, lim(t - .35, 0, T1 - .35) / (T1 - .35)) : lerp(4250, 5100, Math.pow(dolce((t - T1 - .25) / (FINE - T1 - .25)), .9));
const cicli = t => t < .5 ? t * t : .25 + (t - .5);                                 // parte da ferma, poi due passi al secondo
function regia(t) {
  const c = cicli(t) - cicli(DUR) + .02, p = passiA(t), q = { t, passi: Math.floor(p + .001), fase: ((c % 1) + 1) % 1, corsa: PASSO * (c - .02), moto: .25 + .75 * dolce(t / .5) };
  q.riga = q.passi >= 4250 ? "METÀ È FATTA" : "QUASI A METÀ"; q.scatto = t > T1 ? Math.max(0, 1 - (t - T1) / .18) : Math.max(0, (t - T1 + .1) / .1);
  q.presa = t > T1 ? 1 + .42 * Math.exp(-4.5 * (t - T1)) * Math.cos(9 * (t - T1)) : 1;                    // la testa di Slo sulla strada da' un colpo
  const [a, f] = t < T1 ? [0, "prima"] : t < T2 ? [T1 + .1, "presa"] : [T2, "dopo"], via = t < T1 ? T1 : t < T2 ? T2 : 99;
  q.frase = f; q.entra = Math.min(t < .01 ? 1 : a == 0 ? 1 : lim(molla((t - a) / .55), 0, 1.12), via - t < .12 ? Math.max(0, (via - t) / .12) : 9);
  q.bocca = t > T1 && t < T1 + 1.1 ? 1 : .55 + .2 * Math.sin(t * 5); q.chiuso = [1.2, 4.1, 6.3].some(b => t > b && t < b + .12) ? 1 : 0;
  q.ramo = (t - 3.15) / .95; const L = Array.from({ length: 33 }, (_, i) => largo(mil(Math.floor(passiA(lim(t + (i - 16) * .03, 0, DUR)) + .001)), corpoNum(4888))); let w = 0; for (let i = 0; i < 17; i++) w += Math.max(...L.slice(i, i + 17)); q.larg = w / 17;      // il posto piu' largo dei prossimi numeri: PASSI non viene mai toccato
  q.colpo = t > T1 ? Math.exp(-6 * (t - T1)) : 0;
  q.foglie = q.corsa; const tr = -190 - (DUR - t) * 185; q.treno = tr < -480 ? tr + 1160 : tr; q.tv = t - DUR; return q;
}
window.regia = regia;
