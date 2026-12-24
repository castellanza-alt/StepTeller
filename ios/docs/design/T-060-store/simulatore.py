"""T-060: python simulatore.py DATI LINGUA PAESE BUNDLE      (lo chiama scatta.sh, a simulatore spento)
Scrive lingua e paese del telefono in .GlobalPreferences.plist e mette per prima la pagina della schermata Home coi widget dell'app. Di IconState.plist tiene la copia di com'era; non cancella niente."""
import os, plistlib, shutil, sys


def lingua(dati, l, paese):
    f = dati + "/Library/Preferences/.GlobalPreferences.plist"; d = plistlib.load(open(f, "rb")); regione = paese.split("_")[1]
    d["AppleLanguages"] = [l if l.endswith("-" + regione) else "%s-%s" % (l, regione)]; d["AppleLocale"] = paese; plistlib.dump(d, open(f, "wb"), fmt=plistlib.FMT_BINARY)


def ha_widget(pagina, bundle):
    return {x["gridSize"] for x in pagina if isinstance(x, dict) and x.get("elementType") == "widget" and x.get("containerBundleIdentifier") == bundle} >= {"small", "medium"}


def prima_pagina(dati, bundle):
    f = dati + "/Library/SpringBoard/IconState.plist"; d = plistlib.load(open(f, "rb")); n = [i for i, p in enumerate(d["iconLists"]) if ha_widget(p, bundle)]
    assert n, "sulla schermata Home mancano i due widget NEAT, piccolo e medio: metterli a mano una volta"
    if n[0]:
        shutil.copy(f, f + ".prima")
        for k in ("iconLists", "listUniqueIdentifiers"):
            if len(d.get(k, ())) > n[0]:
                d[k].insert(0, d[k].pop(n[0]))
        plistlib.dump(d, open(f, "wb"), fmt=plistlib.FMT_BINARY); print("   widget: ora sono sulla prima pagina")


if __name__ == "__main__":
    dati, l, paese, bundle = sys.argv[1:]; lingua(dati, l, paese); prima_pagina(dati, bundle)
