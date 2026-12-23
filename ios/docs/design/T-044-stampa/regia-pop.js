// T-044: la regia del video della P2, 9 secondi a 60 quadri. Tutto e' funzione del tempo: nell'app diventano un ciclo di passo in Rive e pochi valori animati.
const DUR = 9, CICLO = .9;                                                        // un ciclo = due passi: 54 quadri
const passiV = t => 4180 + 14 * t + (920 - 14 * DUR) * Math.pow(liscio(t / 8.6), 1.9);
const META = (() => { let t = 0; while (passiV(t) < 4250) t += 1 / 240; return t; })(), DOPO = META + 2.3;
const LS = .012, prefissi = (n, c) => { const s = mil(Math.floor(n + .001)); return Array.from({ length: s.length + 1 }, (_, i) => largo(s.slice(0, i), c) + i * c * LS); };
function regia(t) {
  const c = t / CICLO + .02, p = passiV(t), q = { t, tv: t, cicli: c, fase: uno(c), corsa: VELO * C.slo[1] * (c - .02), moto: 1, passi: Math.floor(p + .001), foglie: 0 };
  // il numero: posti delle cifre come media di mezzo secondo
  const cn = corpoNum(4888), N = 31, ora = prefissi(p, cn), M = ora.map(() => 0); let tot = 0;
  for (let i = 0; i < N; i++) { const w = 1 + Math.cos(Math.PI * (i - 15) / 16), f = prefissi(passiV(lim(t + (i - 15) / 60, 0, DUR)), cn); tot += w; f.forEach((x, j) => M[j] += w * (j < f.length - 1 ? (x + f[j + 1]) / 2 : x)); }
  q.celle = ora.slice(0, -1).map((x, j) => M[j] / tot - (ora[j + 1] - x) / 2); q.larg = M[M.length - 1] / tot - cn * LS * 5;
  // targa e frasi: a meta' strada cambiano con un colpo solo
  q.riga = t >= META ? "METÀ È FATTA" : "QUASI A METÀ"; q.scatto = t < META ? liscio(t, META - .12, META) : 1 - liscio(t, META, META + .22);
  q.frase = t < META ? "prima" : t < DOPO ? "presa" : "dopo"; const via = t < META ? META : t < DOPO ? DOPO : 99, a = t < META ? -9 : t < DOPO ? META : DOPO, u = t - a;
  q.entra = Math.min(u > 1.2 ? 1 : 1 - Math.exp(-9 * u) * Math.cos(13 * u), 1 - liscio(t, via - .13, via)); if (t < .01) q.entra = 1;
  q.presa = t > META ? 1 + .30 * Math.exp(-4.5 * (t - META)) * Math.sin(9 * (t - META)) : 1; q.colpo = t > META ? Math.exp(-5 * (t - META)) * Math.sin(10 * (t - META)) : 0;
  // la bocca parla quando arriva una frase, poi sorride; gli occhi: chiude in 3 quadri, resta 4, apre in 5
  const parla = b => { const v = t - b; return v < 0 || v > 1.5 ? 0 : liscio(v, 0, .12) * (1 - liscio(v, 1.15, 1.5)) * (.55 + .35 * Math.sin(v * 15)); }; q.bocca = Math.max(parla(.5), parla(META + .05), parla(DOPO + .05));
  q.chiuso = Math.max(...[105, 273, 438, 459].map(b => { const v = t * 60 - b, a = Math.floor(v), K = [0, .15, .42, 1, 1, 1, 1, .42, .26, .14, .05, 0]; return a < 0 || a > 10 ? 0 : lerp(K[a], K[a + 1], v - a); }));
  q.mondo = Math.round(t * 60) - DUR * 60 + 1; q.treno = -236 + (t - 3.1) * 140; return q;
}
window.regia = regia;
