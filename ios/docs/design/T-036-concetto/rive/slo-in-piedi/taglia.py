"""Taglia l'immagine di William nei pezzi di Slo e completa ogni pezzo sotto quelli che lo coprono.

Ordine dei pezzi, da dietro a davanti: ombra, coda, gamba lontana, braccio lontano, corpo, gamba vicina,
braccio vicino, testa. La trasparenza dei bordi a contorno nero si ricava dai pixel dell'immagine (quanto
inchiostro c'e' in ogni pixel di bordo, sopra il colore pulito di cio' che sta sotto): a riposo i pezzi
ricompongono l'originale, e su fondo scuro non resta alone chiaro.

Uso: python taglia.py   -> prova a riposo nello studio temporaneo (esporta.py scrive i PNG per Rive)
"""
import numpy as np
from scipy import ndimage as ndi
from base import *
from pittura import CHINA, armonico
from regioni import regioni, pezzi_rifiniti as segmenta, PEZZI
from maschere import davanti
from corpo import dipingi_corpo

G = ndi.gaussian_filter
ORDINE = ["coda", "gamba_l", "braccio_l", "corpo", "gamba_v", "braccio_v", "testa"]
GRADO = {"fondo": -1, **{n: i for i, n in enumerate(ORDINE)}}
PERNI = {"testa": (610, 1320), "braccio_v": (540, 1365), "braccio_l": (786.9, 1364.4), "gamba_v": (470, 1790),
         "gamba_l": (745, 1790), "coda": (335, 1735), "corpo": (540, 1790)}
OMBRA = np.array([15.6, 13.8, 0.0], np.float32)       # colore dell'ombra a terra: col suo alfa da' il grigio caldo dell'immagine


def fondale(a, et):
    """Il fondo pulito: bianco e ombra a terra, quest'ultima dal modello liscio di ombra.py (vale anche sotto la
    figura e non porta i residui del JPEG attorno ai contorni). Restituisce (fondo RGB, alfa dell'ombra)."""
    from ombra import ombra_pulita
    m, _ = ombra_pulita(a, et)
    al = np.clip(m / 255.0, 0, 1).astype(np.float32)
    B = 255.0 * (1 - al[..., None]) + OMBRA * al[..., None]
    return B.astype(np.float32), al


LUMA = np.array([0.299, 0.587, 0.114], np.float32)


def copertura(O, U, K=CHINA):
    """Quanto inchiostro K c'e' in ogni pixel O se sotto c'e' il colore U, misurato sulla luminosita' (il colore
    nel JPEG sbava per piu' pixel della luce). Restituisce (alfa, contrasto tra U e K)."""
    yo, yu, yk = O @ LUMA, U @ LUMA, float(K @ LUMA)
    den = yu - yk
    return np.clip((yu - yo) / np.maximum(den, 1.0), 0, 1), den


# Nodi dove una riga del corpo si attacca al contorno della testa: li' il bordo della testa e' nero su nero e vale la
# sola forma, anche nel pixel d'angolo col fondo (misurato, restava una tacca che a testa alzata lasciava un puntino)
NODI_FORMA = {"testa": [(348, 1226, 378, 1254), (403, 1268, 432, 1292), (801, 1296, 830, 1318), (765, 1309, 792, 1327)]}


def matta(a, U, Uc, rgb, sfum, nome, et, ink, grado, zona=None, china=None, fondo=None):
    """Bordi a contorno nero del pezzo: colore china, alfa = inchiostro misurato nel pixel.

    U e' cio' che sta sotto il pezzo a riposo; Uc lo stesso senza le righe ridisegnate. Dove U e' chiaro la misura
    si fa contro U (a riposo il risultato e' l'originale); dove U e' scuro (una riga del pezzo sotto, nascosta)
    l'inchiostro proprio si misura contro Uc, e fuori dal pezzo vale il bordo morbido della sola forma.
    `sfum` e' la sfumatura della pelle del pezzo, `zona` il peso della zona sfumata (dove il pezzo non ha contorno):
    li' ogni segno scuro (punte, pieghe) resta china del pezzo, sopra la pelle sfumata.
    """
    f = np.float32
    M = et == PEZZI.index(nome)
    ink_k = M & ink
    sotto = grado < GRADO[nome]
    Z = np.zeros(et.shape, f) if zona is None else zona
    inz = Z > 0.5
    vic = ndi.binary_dilation(ink_k, iterations=5)
    # il contorno ha un lato interno (verso la pelle del pezzo) e uno esterno: solo quello esterno e' bordo
    d_in = ndi.distance_transform_edt(~(M & ~ink))
    d_out = ndi.distance_transform_edt(~sotto)
    interno = d_in < d_out
    dentro = ink_k & ((ndi.binary_dilation(sotto, iterations=6) & ~interno)
                      | (ndi.binary_dilation(inz & ~ink_k, iterations=6) & inz))
    # a ridosso dei contorni dei pezzi che stanno sopra, l'inchiostro che si misura e' il loro: li' non si tocca
    sopra_ink = ndi.binary_dilation(ink & (grado > GRADO[nome]), iterations=3)
    fuori = sotto & vic & ~sopra_ink
    # fuori dal contorno l'inchiostro non va oltre il profilo di un bordo vero (3 px circa): piu' in la' quello che
    # si misura e' altro (l'alone del JPEG, un particolare del pezzo sotto) e non deve muoversi col pezzo
    tetto = np.clip((3.6 - ndi.distance_transform_edt(~ink_k)) / 2.6, 0, 1).astype(f)
    al_a, den_a = copertura(a, U)
    al_c, den_c = copertura(a, Uc)
    w = np.clip((den_a - 25.0) / 35.0, 0, 1)
    w = w * w * (3 - 2 * w)
    # dove sotto c'e' una riga ridisegnata (U piu' scuro di Uc) la misura contro U non vale
    w = w * (1 - np.clip(((Uc @ LUMA) - (U @ LUMA)) / 40.0, 0, 1))
    geom = G(M.astype(f), 1.25)                     # bordo morbido di ripiego, dalla sola forma del pezzo
    al_pulito = np.where(den_c > 25.0, al_c, 1.0)   # inchiostro del pixel sopra il colore pulito
    al_c = np.where(dentro, al_pulito, np.minimum(geom, al_pulito))
    al = w * al_a + (1 - w) * al_c
    # dove il contorno si fonde con una riga nera del pezzo sotto non c'e' un bordo da misurare: vale la forma
    fus = ndi.binary_dilation(sotto & ink, iterations=3) & ndi.binary_dilation(ink_k, iterations=3)
    wf = np.clip(G(ndi.binary_dilation(fus, iterations=2).astype(f), 1.5) * 1.6, 0, 1)
    nodo = np.zeros(et.shape, f)
    if nome in NODI_FORMA:
        yy, xx = np.indices(et.shape); yy = yy + OY; xx = xx + OX
        for x0, y0, x1, y1 in NODI_FORMA[nome]:
            nodo = np.maximum(nodo, G(((xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)).astype(f), 3.0))
    forma = nodo * geom + (1 - nodo) * np.minimum(geom, al_pulito)      # mai piu' scuro di quanto e' scuro il pixel
    al = wf * forma + (1 - wf) * al
    segni = inz & (M | sotto) & ~dentro & ~sopra_ink & (al > 0.06)        # segni scuri nella zona sfumata
    banda = dentro | fuori | segni
    c = np.where(banda, al, 0.0).astype(f)
    c = np.where(fuori & ~inz, np.minimum(c, tetto), c)
    c[(c < 0.03) & ~dentro] = 0
    if china is not None:
        # pezzi dietro: accanto ai contorni dei pezzi davanti il bordo e' quello del tratto disegnato; il passaggio
        # al bordo misurato del contorno vero si fa in qualche pixel, senza scalino
        wj = np.clip(G(sopra_ink.astype(f), 2.5) * 2.0, 0, 1)
        c = np.where(fuori & ~inz, np.maximum(c, china * wj), c)
    # strato di pelle sotto l'inchiostro: nella zona sfumata la sfumatura, altrove niente nei pixel di bordo
    pelle = np.where(banda, np.where(inz, sfum, 0.0), sfum).astype(f)
    s = np.where((c > 0.02)[..., None], U, rgb)
    alfa = c + (1 - c) * pelle
    pre = c[..., None] * CHINA + ((1 - c) * pelle)[..., None] * s
    out = np.where((alfa > 1e-4)[..., None], pre / np.maximum(alfa, 1e-4)[..., None], rgb)
    if fondo is not None:
        # dove a riposo si vede il fondo, un pezzo puo' portare solo inchiostro, e non piu' di quanto l'immagine ne
        # mostra in quel pixel: niente pelle sfumata oltre i contorni (su fondo scuro sarebbe un filo di luce)
        px = et == PEZZI.index("fondo")
        vero = copertura(a, fondo)[0]
        alfa = np.where(px, np.minimum(alfa, vero), alfa)
        out = np.where(px[..., None], CHINA, out)
    return out.astype(f), np.clip(alfa, 0, 1).astype(f)


def sbava(rgb, alfa, raggio=8):
    """Porta il colore dei pixel opachi dentro quelli trasparenti vicini (per il campionamento ai bordi)."""
    vuoto = alfa < 0.004
    d, (iy, ix) = ndi.distance_transform_edt(vuoto, return_indices=True)
    out = rgb.copy()
    m = vuoto & (d <= raggio)
    out[m] = rgb[iy[m], ix[m]]
    out[vuoto & (d > raggio)] = 0
    return out


def costruisci():
    """Restituisce (originale, fondale, pezzi): pezzi = nome -> (rgb, alfa) sul ritaglio di lavoro."""
    a = carica()
    ink, et, dist, spess = segmenta(a)
    _, _, lab, n = regioni(a)
    M = {n_: et == i for i, n_ in enumerate(PEZZI)}
    grado = np.zeros(et.shape, np.int32)
    for i, n_ in enumerate(PEZZI):
        grado[et == i] = GRADO[n_]
    f = np.float32
    B, ao = fondale(a, et)
    alfe = davanti(ink, et)
    from dietro import completa
    grezzi = dict(completa(a, ink, et, lab))
    puliti = {nome: (g[2], g[3]) for nome, g in grezzi.items()}       # colore senza righe ridisegnate, alfa della sola pelle
    cr, ca, cp = dipingi_corpo(a, ink, et, lab, alfe)[:3]
    grezzi["corpo"] = (cr, ca)
    puliti["corpo"] = (cp, None)
    zone = {}
    for nome in ("gamba_v", "braccio_v", "testa"):
        grezzi[nome] = (a.copy(), alfe[nome][0])
        zone[nome] = alfe[nome][1]
    pz = {}
    U = B.copy(); Uc = B.copy()
    for nome in ORDINE:
        g_rgb, g_alfa = grezzi[nome][:2]
        rgb, alfa = matta(a, U, Uc, g_rgb, g_alfa, nome, et, ink, grado, zone.get(nome),
                          grezzi[nome][4] if len(grezzi[nome]) > 4 else None, B)
        pz[nome] = (rgb, alfa)
        U = rgb * alfa[..., None] + U * (1 - alfa[..., None])
        pc, pa = puliti.get(nome, (rgb, None))
        pa = alfa if pa is None else np.minimum(pa, alfa)
        Uc = pc * pa[..., None] + Uc * (1 - pa[..., None])
    pz["ombra"] = (np.broadcast_to(OMBRA, a.shape).copy(), ao)
    return a, B, pz


if __name__ == "__main__":
    from posa import componi, MARG
    a, B, pz = costruisci()
    riposo = componi(pz, ordine=["ombra"] + ORDINE)[MARG:MARG + ALT, MARG:MARG + LARG]
    d = np.abs(riposo - a).max(2)
    print("riposo: differenza media %.2f, 99%% %.1f, 99.9%% %.1f, max %.0f, pixel>12: %d, >25: %d" % (
        d.mean(), np.percentile(d, 99), np.percentile(d, 99.9), d.max(), (d > 12).sum(), (d > 25).sum()))
    salva(riposo, "riposo.png")
    salva(np.clip(d[..., None] * 8, 0, 255).repeat(3, 2), "riposo-diff.png")
    ys, xs = np.where(d > 20)
    if len(ys):
        import collections
        c = collections.Counter(zip(((xs + OX) // 40 * 40).tolist(), ((ys + OY) // 40 * 40).tolist()))
        print("zone con differenza >20:", sorted(c.items(), key=lambda t: -t[1])[:16])
