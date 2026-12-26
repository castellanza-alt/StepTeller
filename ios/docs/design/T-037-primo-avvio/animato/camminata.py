"""La camminata di Slo di tre quarti (T-037, consegna B), separata dal resto: se arriva un'immagine di Slo di profilo,
si sostituisce questo file e basta (stessa funzione, stessi canali).

Rispetto alla A il passo e' quasi doppio, il piede si stacca alto con la punta in giu', avanza e si appoggia di tacco;
il peso passa da una gamba all'altra (il busto va sopra il piede a terra e ci si inclina sopra), il corpo e' piu'
basso subito dopo ogni appoggio e piu' alto quando la gamba libera passa sotto; testa e coda arrivano dopo.
I limiti delle gambe sono quelli provati in Rive sulle pose (prova_rive.py e pose della consegna B): fino a 55 px
avanti e indietro e 45 px in alto non si vede nessun taglio.

Unita': px dell'immagine di William; la fase avanza della strada fatta dai piedi diviso la strada di un ciclo, quindi
il piede a terra va sempre alla velocita' del terreno (niente pattinare).
"""
import numpy as np
from anima import gobba, segue, ritarda

A, S, H = 44.0, 0.60, 34.0              # mezzo passo, parte del ciclo a terra, alzata del piede
G = 2 * A / S                           # strada di un ciclo (due passi), px


def piede(psi):
    psi = np.asarray(psi, float) % 1.0
    x_terra = A * (1 - 2 * psi / S)
    s = np.clip((psi - S) / (1 - S), 0, 1)
    m = -2 * A * (1 - S) / S
    x_aria = ((2 * s ** 3 - 3 * s ** 2 + 1) * -A + (s ** 3 - 2 * s ** 2 + s) * m
              + (-2 * s ** 3 + 3 * s ** 2) * A + (s ** 3 - s ** 2) * m)
    y_aria = -H * np.sin(np.pi * s ** 0.8) ** 1.4
    # si stacca di punta (piede inclinato in giu' davanti), avanza, arriva di tacco (punta su), poi si appiattisce
    r_aria = 7.0 * gobba(s, 0.18, 0.2) - 9.0 * gobba(s, 0.78, 0.24)
    r_terra = -3.0 * gobba(psi, 0.03, 0.05)
    terra = psi < S
    return np.where(terra, x_terra, x_aria), np.where(terra, 0.0, y_aria), np.where(terra, r_terra, r_aria)


def passo(fase):
    """Canali del passo per la fase data (cicli, crescente). Restituisce un dizionario (nodo, proprieta') -> valori."""
    fase = np.asarray(fase, float)
    due = 2 * np.pi * fase
    c = {}
    for nome, sf in (("gamba_v", 0.0), ("gamba_l", 0.5)):
        x, y, r = piede(fase + sf)
        c[nome, "x"], c[nome, "y"], c[nome, "rot"] = x, y, r
    # appoggio della gamba vicina a fase 0, della lontana a 0,5
    w = (fase * 2) % 1.0                                    # 0 = un piede tocca terra
    basso = gobba(w, 0.08, 0.16) + gobba(w, 1.08, 0.16)     # il corpo cede subito dopo l'appoggio
    alto = gobba(w, 0.5, 0.22)                              # e si alza quando la gamba libera passa sotto
    c["busto", "y"] = np.clip(5.0 + 7.0 * basso - 5.0 * alto, -0.3, 12.5)
    peso = np.sin(due - 2 * np.pi * 0.12)                   # +1 = peso sulla gamba vicina
    c["busto", "x"] = 3.2 * peso
    c["busto", "rot"] = -1.9 * peso
    c["busto", "sy"] = 1 - 0.006 * basso + 0.004 * alto
    c["busto", "sx"] = 1 + 0.004 * basso
    c["testa", "rot"] = 0.9 * ritarda(peso, 5, False) + 0.6
    c["braccio_v", "rot"] = 7.0 + 9.0 * np.cos(due - 2 * np.pi * 0.06)
    c["braccio_l", "rot"] = -5.0 - 11.0 * np.cos(due - 2 * np.pi * 0.08)
    c["coda", "rot"] = 4.0 * np.sin(due - 2 * np.pi * 0.25) + 1.0 * np.cos(2 * (due - 2 * np.pi * 0.2))
    c["ombra", "sx"] = 1 + 0.015 * basso - 0.01 * alto
    c["ombra", "x"] = -2.5 * peso
    c["figura", "sy"] = 1 - 0.010 * basso
    c["figura", "sx"] = 1 + 0.006 * basso
    c["figura", "rot"] = 2.2 + 0.0 * fase                   # si sporge appena in avanti camminando
    return c
