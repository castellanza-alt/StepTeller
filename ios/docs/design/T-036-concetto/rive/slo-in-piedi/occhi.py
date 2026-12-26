"""Occhi di Slo: li stacca dalla testa (servono al battito di ciglia) e ridipinge la pelle che coprono.

Ogni occhio (disco nero, bianco, riflessi, contorno e ciglia) diventa un pezzo a se', sopra la testa: per chiudere
l'occhio si schiaccia il pezzo in verticale attorno al suo perno, e sotto compare la pelle ridipinta. L'occhio di
destra tocca il contorno della testa e una ciglia lo scavalca: il contorno resta alla testa (ridisegnato dove
l'inchiostro dell'occhio vi si fondeva), le ciglia vanno con l'occhio.
"""
import numpy as np
from scipy import ndimage as ndi
from base import *
from pittura import CHINA, armonico, stendi, maschera_tratto

G = ndi.gaussian_filter
f = np.float32
LUMA = np.array([0.299, 0.587, 0.114], f)

ZONA_S = (420, 905, 695, 1175)          # occhio a sinistra nell'immagine
ZONA_D = (840, 925, 1000, 1146)         # occhio a destra
PERNI_OCCHI = {"occhio_s": (581.0, 1097.0), "occhio_d": (898.0, 1082.0)}

# contorno della testa accanto all'occhio destro, misurato riga per riga (y, x): bordo interno e bordo esterno
# (dove il valore passa a meta' tra pelle e china, coordinate dei centri dei pixel).
# Dove l'inchiostro dell'occhio vi si fonde (ciglia) i valori sono interpolati.
CT_DENTRO = [(896, 949.3), (902, 951.3), (908, 953.4), (914, 955.5), (920, 957.2), (926, 958.9), (932, 960.8),
             (938, 962.5), (944, 964.3), (950, 965.5), (956, 966.5), (962, 967.6), (968, 968.7), (974, 969.9),
             (980, 970.9), (986, 971.1), (992, 971.3), (998, 971.5), (1004, 971.9), (1010, 972.6), (1020, 973.1),
             (1030, 973.3), (1040, 973.6), (1050, 974.0), (1060, 975.4), (1070, 976.5), (1080, 978.7), (1090, 981.1),
             (1100, 983.3), (1110, 984.3), (1120, 985.6), (1130, 986.3), (1140, 985.4), (1150, 984.1), (1160, 981.4)]
CT_FUORI = [(962, 977.4), (968, 978.5), (974, 979.4), (980, 980.3), (986, 980.9), (992, 981.4), (998, 981.8),
            (1004, 982.2), (1010, 982.9)]
# la ciglia che scavalca il contorno: tutto l'inchiostro qui dentro va con l'occhio
# (in alto il bordo passa due pixel sopra la ciglia, misurata riga per riga: da 982,980 sale a 993,975; col bordo piu'
# basso la punta che sporge dalla testa usciva piu' sottile dell'originale)
CIGLIA_D = [(950, 982.5), (972, 982.0), (981.5, 980.5), (983.5, 976.0), (989, 973.0), (996, 970.5), (1000, 972.0),
            (1000, 986.5), (990, 994.0), (976, 998.0), (950, 998.0)]


# il bianco dell'occhio e' chiuso dal contorno tranne in un punto, in basso, dove la riga della palpebra si interrompe
# (o si fa sottile e chiara): li' lo chiude un tratto finto, lungo la riga che manca
CHIUSURE = {"occhio_s": [(474, 1103), (480, 1113), (486, 1121), (493, 1129)],
            "occhio_d": [(957, 1085), (953, 1100), (947.7, 1110), (940.9, 1120), (933, 1130)]}


def _misura_bordo(V, tab, verso=1, semi=5, minimo=215):
    """Il bordo di una riga nera (dove il valore passa a meta' tra chiaro e scuro), riga per riga, cercato vicino
    alla tabella `tab` [(y, x)]; verso=1: chiaro a sinistra. Dove il chiaro pieno non c'e' (l'inchiostro dell'occhio
    si fonde col contorno) resta la forma della tabella, raccordata ai tratti misurati.
    Restituisce ([(y, x)], righe, misurato, colmo): `misurato` dice riga per riga se il bordo si vede
    nell'immagine, `colmo` dove comincia accanto al bordo la pelle piena (verso=1; altrimenti il fondo)."""
    ys = np.arange(int(tab[0][0]), int(tab[-1][0]) + 1)
    xt = np.interp(ys, [p[0] for p in tab], [p[1] for p in tab])
    mis = np.full(len(ys), np.nan)
    colmo = np.full(len(ys), np.nan)
    for i, (y, x0) in enumerate(zip(ys, xt)):
        xs = np.arange(int(round(x0)) - semi, int(round(x0)) + semi + 1)
        v = V[y - OY, xs - OX]
        if verso < 0:
            v, xs = v[::-1], xs[::-1]
        chiaro, scuro = v[:semi].max(), v[semi:].min()
        if chiaro < minimo or scuro > 40:
            continue
        liv = (chiaro + scuro) / 2.0
        j = int(np.argmax(v < liv))
        if j == 0:
            continue
        x = xs[j - 1] + (v[j - 1] - liv) / (v[j - 1] - v[j]) * (xs[j] - xs[j - 1])
        if abs(x - x0) < 1.2:
            mis[i] = x
            colmo[i] = xs[:semi][np.where(v[:semi] >= chiaro - 8)[0][-1]]       # il piu' vicino al bordo
    ok = np.isfinite(mis)
    d = np.interp(ys, ys[ok], (mis - xt)[ok])
    d = ndi.gaussian_filter1d(ndi.median_filter(d, size=5, mode="nearest"), 2.0, mode="nearest")
    return list(zip(ys.tolist(), (xt + d).tolist())), ys, ok, colmo


def _x_di(curva, yy):
    c = np.asarray(curva, np.float64)
    return np.interp(yy, c[:, 0], c[:, 1])


def copertura(O, U, K=CHINA):
    yo, yu, yk = O @ LUMA, U @ LUMA, float(K @ LUMA)
    den = yu - yk
    return np.clip((yu - yo) / np.maximum(den, 1.0), 0, 1), den


def _scatola(z):
    yy, xx = np.indices((ALT, LARG)); yy = yy + OY; xx = xx + OX
    return (xx >= z[0]) & (xx < z[2]) & (yy >= z[1]) & (yy < z[3])


def _strato(a, pieno, ink, U, alone, forma=None):
    """Pezzo dell'occhio: dentro i pixel dell'immagine; sul bordo china con l'alfa misurato sopra il colore U.

    `alone` e' la zona attorno all'occhio dove la pelle sotto e' ridipinta pulita: li' l'ombra morbida che l'immagine
    ha attorno all'occhio (grigia, larga una dozzina di pixel sopra la palpebra) resta al pezzo come velo di china
    leggero, e si schiaccia con lui; l'alfa si spegne verso il bordo della zona.
    """
    d_out = ndi.distance_transform_edt(~pieno)
    d_in = ndi.distance_transform_edt(pieno)
    cov, den = copertura(a, U)
    # Dentro l'inchiostro dell'occhio, dove sotto c'e' gia' del nero (il contorno della testa, che le ciglia toccano),
    # la copertura misurata non dice nulla: se la testa li' e' piu' scura dell'immagine viene zero, e nella ciglia
    # restava un forellino che a riposo non si vede (nero su nero) ma a occhio mezzo chiuso, sopra la pelle, si'.
    # Li' vale la copertura che lo stesso grigio avrebbe sopra la pelle
    cov_pelle = np.clip((240.0 - a @ LUMA) / (240.0 - float(CHINA @ LUMA)), 0, 1)
    cov = np.where(pieno & ink & (den < 150.0), np.maximum(cov, cov_pelle), cov)
    geom = G(pieno.astype(f), 1.25)
    tetto = np.clip((3.6 - d_out) / 2.6, 0, 1)
    w = np.clip((den - 25.0) / 35.0, 0, 1); w = w * w * (3 - 2 * w)
    spegni = np.clip(ndi.distance_transform_edt(alone | pieno) / 3.0, 0, 1)
    fuori = np.where(alone, cov * spegni, np.minimum(cov, tetto))
    mis = np.where(pieno, cov, fuori)
    al = w * mis + (1 - w) * geom
    if forma is not None:                      # sul contorno della testa vale la sola forma (nero su nero)
        al = forma * geom + (1 - forma) * al
    bordo = (pieno & ink & (d_in <= 3.0)) | (~pieno & ((d_out <= 4.0) | alone))
    alfa = np.where(bordo, al, pieno.astype(f)).astype(f)
    # dove il pezzo finisce in piena luce (il varco chiuso a mano) il bordo e' morbido
    chiaro = pieno & ~ink & ~bordo
    alfa = np.where(chiaro, np.clip(G(pieno.astype(f), 1.0) * 1.6 - 0.3, 0, 1), alfa).astype(f)
    alfa[alfa < 0.03] = 0
    rgb = np.where(bordo[..., None], CHINA, a).astype(f)
    return rgb, np.clip(alfa, 0, 1)


def velo(a, pieno, alfa):
    """Velo scuro per un occhio: china su tutto l'interno dell'occhio (`pieno`: disco, riflessi, bianco).

    Sta sopra il pezzo dell'occhio e si schiaccia con lui; a riposo e' invisibile, l'animazione lo fa comparire mentre
    l'occhio si chiude: cosi' l'occhio chiuso e' una riga nera piena, senza il filo chiaro dei riflessi schiacciati.
    Finisce due pixel dentro il contorno nero dell'occhio (li' non si vede) e non esce mai dal pezzo."""
    m = G(ndi.binary_erosion(pieno, iterations=2).astype(f), 1.0)
    al = np.minimum(np.clip(m * 1.6 - 0.1, 0, 1), alfa) * pieno
    al[al < 0.03] = 0
    return np.broadcast_to(CHINA, a.shape).astype(f).copy(), al.astype(f)


def stacca_occhi(a, testa_rgb, testa_alfa, B, veli=None):
    """Restituisce (testa_rgb, testa_alfa, {"occhio_s": (rgb, alfa), "occhio_d": (rgb, alfa)}).
    Se `veli` e' un dizionario, ci mette i veli scuri dei due occhi: {"buio_s": (rgb, alfa), "buio_d": (rgb, alfa)}."""
    yy, xx = np.indices((ALT, LARG)); yy = yy + OY; xx = xx + OX
    V = a.max(2)
    ink = V < SOGLIA
    lontano = ndi.distance_transform_edt(~ink) >= 7.0
    rosa = ndi.binary_dilation((a[..., 0] - a[..., 1] > 40) & ~ink, iterations=3)      # le guance
    # --- inchiostro di ciascun occhio ---
    ink_s = ink & _scatola(ZONA_S)
    ct_dentro, ys_d, ok_d, colmo_d = _misura_bordo(V, CT_DENTRO)     # le tabelle fanno da guida: il bordo vero si misura
    ct_fuori = _misura_bordo(V, CT_FUORI, verso=-1)[0]
    x_dentro = _x_di(ct_dentro, yy) + 0.5       # soglia sulle colonne: il pixel che contiene il bordo sta col contorno
    # Dove tra occhio e contorno la pelle si vede (righe "vere"), il bordo interno del contorno e' gia' nell'immagine,
    # con la sua ombra morbida: da li' in poi la testa tiene i pixel dell'immagine. Dove l'inchiostro dell'occhio si
    # fonde col contorno il bordo si ridisegna. `confine`: prima colonna che resta alla fascia del contorno.
    vero = ndi.gaussian_filter1d(ndi.minimum_filter1d(ok_d.astype(f), 3), 1.0)
    xv = np.array([p[1] for p in ct_dentro])
    da = np.where(ok_d, np.maximum(np.nan_to_num(colmo_d, nan=0.0), xv - 2.5), xv)
    da = ndi.gaussian_filter1d(np.interp(ys_d, ys_d[ok_d], da[ok_d]), 1.0, mode="nearest")
    w_vero = np.interp(yy[:, 0], ys_d, vero, left=0.0, right=0.0)[:, None].astype(f)
    confine = (x_dentro - 0.5) * (1 - w_vero) + np.interp(yy[:, 0], ys_d, da)[:, None] * w_vero
    ciglia = poligono(CIGLIA_D) > 0.5
    nucleo = ink & _scatola(ZONA_D) & (xx < x_dentro - 2.0)
    # dove l'inchiostro dell'occhio arriva al contorno della testa (le ciglia), il pezzo entra nel contorno di 3-4 px
    # (nero su nero): cosi' tra i due non resta una fessura. Solo sulle righe del contatto, non lungo il contorno.
    contatto = nucleo & (xx > x_dentro - 3.5)
    piede = ink & _scatola(ZONA_D) & (xx >= x_dentro - 2.0) & (xx < x_dentro + 3.5) \
        & ndi.binary_dilation(contatto, structure=np.ones((1, 13), bool))
    ink_d = nucleo | piede | (ink & ciglia)
    chiude = {k: maschera_tratto(catmull(v, 1.0), 2.6) > 0.3 for k, v in CHIUSURE.items()}
    pieno_s = ndi.binary_fill_holes(ink_s | chiude["occhio_s"])
    # i vuoti chiusi tra ciglia e contorno (pelle chiara) vanno con l'occhio: si chiudono contando anche il contorno
    banda = ink & _scatola(ZONA_D) & (xx >= x_dentro - 2.0)
    pieno_d = (ndi.binary_fill_holes(ink_d | banda | chiude["occhio_d"]) & ~(banda & ~ink_d))
    # --- pelle sotto gli occhi ---
    rgb_t = testa_rgb.copy()
    alfa_t = testa_alfa.copy()
    dentro_testa = (alfa_t > 0.98) | (_scatola(ZONA_D) & (xx < x_dentro))
    aloni = {}
    for nome, pieno, destro in (("occhio_s", pieno_s, False), ("occhio_d", pieno_d, True)):
        dom = (ndi.binary_dilation(pieno, iterations=9) | (ndi.binary_dilation(pieno, iterations=17) & ~rosa)) & dentro_testa
        if destro:
            dom &= xx < confine
        fonte = dentro_testa & (testa_alfa > 0.98) & lontano & ~dom & ndi.binary_dilation(dom, iterations=3)
        armonico(rgb_t, dom, fonte)
        aloni[nome] = dom & ~pieno
    # --- contorno della testa accanto all'occhio destro ---
    # Nel pezzo tagliato questa fascia porta solo china, con l'alfa misurato: tra occhio e contorno resta un filo di
    # pelle che cosi' sarebbe trasparente (a occhio chiuso ci passerebbe il fondo), e dove l'inchiostro dell'occhio si
    # fonde col contorno non c'e' un bordo interno. Qui la fascia diventa piena: sotto la pelle ridipinta (quella di
    # due pixel piu' a sinistra, riga per riga), sopra la china col bordo interno ridisegnato lungo CT_DENTRO.
    # Agli estremi (in alto e in basso, dove l'occhio non arriva) sfuma nel contorno com'era.
    fin = np.clip((yy - 924.0) / 6.0, 0, 1) * np.clip((1108.0 - yy) / 6.0, 0, 1)
    curva = [(x, y) for y, x in ct_dentro]
    a_destra = G(poligono(curva + [(1060, ct_dentro[-1][0]), (1060, ct_dentro[0][0])]), 0.8)
    fascia = _scatola(ZONA_D) & (xx >= confine) & (xx <= x_dentro + 7.0)
    col = np.clip(np.floor(confine - 1.0).astype(int) - OX, 0, LARG - 1)
    pelle_rif = np.take_along_axis(rgb_t, col[..., None].repeat(3, 2), axis=1)
    nuovo = rgb_t.copy()
    nuovo[fascia] = pelle_rif[fascia]
    stendi(nuovo, (a_destra * _scatola(ZONA_D)).astype(f), CHINA)
    nuovo = np.where(fascia[..., None], w_vero[..., None] * a + (1 - w_vero[..., None]) * nuovo, nuovo).astype(f)
    # piena fin dentro il nero del contorno: a sinistra del bordo sempre, piu' a destra finche' c'e' un pixel pieno oltre
    pieno_a_destra = np.maximum.accumulate(((testa_alfa >= 0.98) & fascia)[:, ::-1], axis=1)[:, ::-1]
    alfa_n = np.where((_scatola(ZONA_D) & (xx < x_dentro)) | (fascia & pieno_a_destra), 1.0, alfa_t).astype(f)
    w = (fin * _scatola(ZONA_D))[..., None].astype(f)
    pre = w * nuovo * alfa_n[..., None] + (1 - w) * rgb_t * alfa_t[..., None]
    alfa_t = (w[..., 0] * alfa_n + (1 - w[..., 0]) * alfa_t).astype(f)
    rgb_t = np.where(alfa_t[..., None] > 1e-4, pre / np.maximum(alfa_t, 1e-4)[..., None], rgb_t).astype(f)
    a_destra = a_destra * fin
    # --- la ciglia che sporge dalla testa: fuori dal contorno la testa non porta nulla ---
    x_fuori = _x_di(ct_fuori, yy)
    righe = (yy >= 971) & (yy <= 1001)
    dentro = G(poligono([(x, y) for y, x in ct_fuori] + [(900, ct_fuori[-1][0]), (900, ct_fuori[0][0])]), 0.9)
    alfa_t = np.where(righe & (xx > x_fuori - 2.0), np.minimum(alfa_t, dentro), alfa_t).astype(f)
    # --- i due pezzi ---
    U = rgb_t * alfa_t[..., None] + B * (1 - alfa_t[..., None])
    # "sola forma" vale sul contorno della testa (nero su nero), non sulla punta della ciglia che ne esce: li' sotto
    # c'e' il fondo e il bordo e' quello misurato, come nell'originale
    # (e solo dove il contorno ridisegnato e' gia' nero pieno: sul suo bordo interno, dove tra occhio e contorno resta
    # un filo di pelle, vale l'inchiostro misurato, altrimenti quel filo a riposo si chiudeva di un pixel)
    forma_d = np.clip((a_destra - 0.75) / 0.2, 0, 1) * np.where(righe, dentro, 1.0)
    occhi = {"occhio_s": _strato(a, pieno_s, ink, U, aloni["occhio_s"]),
             "occhio_d": _strato(a, pieno_d, ink, U, aloni["occhio_d"], forma_d)}
    # oltre il piede, dentro il contorno della testa, l'occhio non porta nulla (solo la ciglia che lo scavalca)
    r, al = occhi["occhio_d"]
    oltre = _scatola((ZONA_D[0], ZONA_D[1] - 30, ZONA_D[2] + 60, ZONA_D[3] + 30)) & (xx >= x_dentro + 5.0) \
        & ~ndi.binary_dilation(ciglia, iterations=4)
    al = np.where(oltre, 0.0, al)
    # dove tra occhio e contorno la pelle si vede, da `confine` in poi i pixel sono il bordo interno del contorno della
    # testa, che sta alla testa (vedi sopra): l'occhio li' non porta nulla. Prima ne teneva un filo grigio che, a
    # occhio mezzo chiuso, si staccava dal contorno e restava sulla pelle come una riga di puntini
    via = _scatola(ZONA_D) & (xx >= confine) & ~ndi.binary_dilation(ciglia, iterations=4)
    # l'interno dell'occhio destro senza i vuoti tra le ciglia e il contorno della testa: quelli sono pelle. Nell'immagine
    # sono piu' bianchi della pelle attorno (253 contro 243): a occhio mezzo chiuso, spostati di qualche pixel, si
    # vedevano come un puntino chiaro. Prendono il colore della pelle ridipinta sotto (mai piu' chiari di lei)
    dentro_d = ndi.binary_fill_holes(ink_d | chiude["occhio_d"]) & pieno_d
    vuoti = (pieno_d & ~dentro_d)[..., None]
    r = np.where(vuoti, np.minimum(r, pelle_rif), r).astype(f)
    al = np.where(via, al * (1 - w_vero), al).astype(f)
    # dove una ciglia tocca il contorno della testa il suo bordo deve restare continuo: un pixel piu' vuoto dei due
    # vicini di riga (il bordo del contorno, che la misura lascia alla testa) si riempie fino quasi al piu' basso dei due
    lati = np.minimum(np.roll(al, 1, axis=1), np.roll(al, -1, axis=1)) * 0.9
    colma = _scatola(ZONA_D) & (np.abs(xx - x_dentro) < 3.0) & (al < lati)
    r = np.where((colma & ~pieno_d)[..., None], CHINA, r).astype(f)
    al = np.where(colma, lati, al).astype(f)
    occhi["occhio_d"] = (r, al)
    if veli is not None:
        veli["buio_s"] = velo(a, pieno_s, occhi["occhio_s"][1])
        veli["buio_d"] = velo(a, dentro_d, occhi["occhio_d"][1])
        veli["_diag"] = (pieno_d, dentro_d)
    return rgb_t, alfa_t, occhi


if __name__ == "__main__":
    import taglia
    from posa import componi, ritaglio, foglio, MARG
    a, B, pz = taglia.costruisci()
    rt, at, occhi = stacca_occhi(a, pz["testa"][0], pz["testa"][1], B)
    pz2 = dict(pz); pz2["testa"] = (rt, at); pz2.update(occhi)
    ordine = ["ombra"] + taglia.ORDINE + ["occhio_s", "occhio_d"]
    riposo = componi(pz2, ordine=ordine)[MARG:MARG + ALT, MARG:MARG + LARG]
    d = np.abs(riposo - a).max(2)
    for nome, z in (("sinistro", ZONA_S), ("destro", (830, 900, 1010, 1160))):
        dz = d[z[1] - OY:z[3] - OY, z[0] - OX:z[2] - OX]
        print("occhio %s: differenza a riposo media %.2f, 99%% %.1f, max %.0f, pixel>12: %d, >25: %d" % (
            nome, dz.mean(), np.percentile(dz, 99), dz.max(), (dz > 12).sum(), (dz > 25).sum()))
    np.savez_compressed(f"{TMP}/studio/occhi.npz", rt=rt.astype(np.uint8), at=(at * 255).astype(np.uint8),
                        **{k + "_rgb": v[0].astype(np.uint8) for k, v in occhi.items()},
                        **{k + "_a": (v[1] * 255).astype(np.uint8) for k, v in occhi.items()})
    P = dict(taglia.PERNI); P.update(PERNI_OCCHI)
    for scuro in (False, True):
        fondo = (14, 20, 48) if scuro else (255, 255, 255)
        ims = []
        for sy in (1.0, 0.6, 0.3, 0.1, None):
            if sy is None:
                c = componi({k: v for k, v in pz2.items() if not k.startswith("occhio")}, fondo=fondo, ordine=ordine, perni=P)
            else:
                c = componi(pz2, {"occhio_s": dict(sy=sy), "occhio_d": dict(sy=sy)}, fondo=fondo, ordine=ordine, perni=P)
            ims.append(ritaglio(c, (410, 880, 1050, 1200), k=1))
        print(foglio(ims, "occhi%s.png" % ("-scuro" if scuro else ""), colonne=2))
