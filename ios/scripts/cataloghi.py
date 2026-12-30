#!/usr/bin/env python3
"""Generates the NEAT String Catalogs from the translation sheets.

Sources, both in localizzazione/ (sheet «Testi», one row per text, stable ID, one column per language):
  NEAT_2.0_testi_nuovi.xlsx     the texts of 2.0; a row here wins over the same ID in the other one
  NEAT_testi_tradotti.xlsx      the texts of 1.x, already translated
  in_attesa.txt                 the IDs still without a translation: only these may miss one
Output (never edit by hand: regenerated):
  App/Localizable.xcstrings       app texts
  Shared/Widget.xcstrings         widget and notification texts (table «Widget», in the app and in the extension)
  App/InfoPlist.xcstrings         Health permissions of the app
  LiveActivity/InfoPlist.xcstrings  Health permission of the widget

Rules:
  - only the IDs written in the Swift code go in the catalogs; the key is the ID, the comment is «Contesto»;
  - {placeholder} → %1$@, %2$@… in the order of «Segnaposto» (PARAMS for the old sheet), which is the order of `Phrase`;
  - .one/.other rows → one key with plural variants, whole sentences; the number that chooses is one more argument, after the
    others (%lld, never written);
  - a «one» may leave the number out («una maratona»): the other placeholders keep their place;
  - *…* are the red parts: as many in every language;
  - a language without the text is left out (the app shows Italian); with a translation of the old sheet, that one, to review.

Usage: python3 scripts/cataloghi.py   (needs openpyxl: pip install openpyxl)
"""
import json
import re
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
OLD = ROOT / "localizzazione" / "NEAT_testi_tradotti.xlsx"
NEW = ROOT / "localizzazione" / "NEAT_2.0_testi_nuovi.xlsx"
WAITING = ROOT / "localizzazione" / "in_attesa.txt"

# sheet column → language code (the first is the development language)
LANGUAGES = [
    ("Italiano", "it"),
    ("Inglese (EN)", "en"),
    ("Spagnolo (ES)", "es"),
    ("Francese (FR)", "fr"),
    ("Tedesco (DE)", "de"),
    ("Portoghese Brasile (PT-BR)", "pt-BR"),
    ("Giapponese (JA)", "ja"),
    ("Coreano (KO)", "ko"),
    ("Cinese semplificato (ZH-Hans)", "zh-Hans"),
    ("Cinese tradizionale (ZH-Hant)", "zh-Hant"),
]
# plural categories used by iOS (CLDR) per language
PLURAL_CATEGORIES = {"ja": ["other"], "ko": ["other"], "zh-Hans": ["other"], "zh-Hant": ["other"]}

# Order of the placeholders in the old sheet, which has no column for it. Keys without an entry: no parameters.
PARAMS = {
    "set.backup.confirm.body": ["data"],
    "set.streak.startValue": ["data", "n"],
    "set.version": ["versione"],
    "st.chart.bar.vo": ["giorno", "valore"],
    "st.chart.goal.vo": ["valore"],
    "st.jolly.vo": ["n"],
    "st.streak.vo": ["n"],
    "w.inline": ["passi"],
    "w.of": ["obiettivo"],
    "w.vo.steps": ["passi", "obiettivo"],
}

INFO_PLIST = {
    "p.health.read": ("app", "NSHealthShareUsageDescription"),
    "p.health.write": ("app", "NSHealthUpdateUsageDescription"),
    "p.health.widget": ("widget", "NSHealthShareUsageDescription"),
}


def base(row_id):
    """A plural has two rows and one key."""
    return row_id.rsplit(".", 1)[0] if row_id.endswith((".one", ".other")) else row_id


def load(path):
    rows = list(openpyxl.load_workbook(path)["Testi"].iter_rows(values_only=True))
    return {r[0]: dict(zip(rows[0], r)) for r in rows[1:] if r[0]}


def written_in_code():
    """Every string literal of the app that may be a key."""
    found = set()
    for folder in ("App", "Shared", "LiveActivity", "Sources"):
        for file in sorted((ROOT / folder).rglob("*.swift")):
            found |= set(re.findall(r'"([a-z0-9]+(?:\.[A-Za-z0-9]+)+)"', file.read_text(encoding="utf-8")))
    return found


def params_of(key, row):
    if "Segnaposto (in ordine)" in row:
        return re.findall(r"\{(\w+)\}", row["Segnaposto (in ordine)"] or "")
    return PARAMS.get(key, [])


def to_format(where, text, params, one=False, plural=False):
    """{name} → %N$@. In «one» of the old sheet a written 1 becomes the number."""
    if one and "{" not in text and params:
        text = re.sub(r"(?<!\d)1(?!\d)", "{" + params[0] + "}", text)
    found = re.findall(r"\{(\w+)\}", text)
    # «Un giorno con almeno {passi} passi»: in «one» the number may be left out
    if sorted(found) != sorted(params) and not (one and len(params) - len(found) == 1 and set(found) < set(params)):
        sys.exit(f"{where}: segnaposto {found}, attesi {params}")
    # a plural always goes through a format, also without placeholders
    if not params and not plural:
        return text
    text = text.replace("%", "%%")
    for i, name in enumerate(params, 1):
        text = text.replace("{" + name + "}", f"%{i}$@")
    return text


def unit(value, state="translated"):
    return {"stringUnit": {"state": state, "value": value}}


def localization(key, rows, col, lang, state="translated"):
    """One language of a key, whole; None if a text is missing."""
    texts = {i: (row.get(col) or "").strip() for i, row in rows.items()}
    if not all(texts.values()):
        return None
    out = {}
    for i, text in texts.items():
        red = rows[i]["Italiano"].count("*")
        if text.count("*") != red:
            sys.exit(f"{i} [{lang}]: {text.count('*')} asterischi, attesi {red}")
        form = i.rsplit(".", 1)[1] if i != key else ""
        out[form] = to_format(f"{i} [{lang}]", text, params_of(key, rows[i]), form == "one", bool(form))
    if "" in out:
        return unit(out[""], state)
    variants = {c: unit(out[c], state) for c in PLURAL_CATEGORIES.get(lang, ["one", "other"])}
    number = len(params_of(key, rows[f"{key}.other"])) + 1
    return {**unit("%#@n@", state),
            "substitutions": {"n": {"argNum": number, "formatSpecifier": "lld", "variations": {"plural": variants}}}}


def comment(key, rows):
    row = next(iter(rows.values()))
    limit, order = row.get("Limite (caratteri)") or "—", params_of(key, row)
    parts = [(row.get("Schermata") or "").strip() + ".", (row.get("Contesto") or "").strip()]
    if order:
        parts.append("Segnaposto: " + ", ".join(f"%{i}$@ = {n}" for i, n in enumerate(order, 1)) + ".")
    if (row.get("Genere") or "—") != "—":
        parts.append(f"Genere: {row['Genere']}.")
    if limit != "—":
        parts.append(f"Limite: {limit}.")
    return " ".join(parts)


def grouped(rows):
    out = {}
    for i, row in rows.items():
        out.setdefault(base(i), {})[i] = row
    return out


def build():
    old, new = grouped(load(OLD)), grouped(load(NEW))
    waiting = set(WAITING.read_text(encoding="utf-8").split())
    code = written_in_code()
    unused = [k for k in new if k not in code and k not in INFO_PLIST]
    if unused:
        sys.exit(f"testi nuovi che il codice non usa: {unused}")
    tables = {"App/Localizable.xcstrings": {}, "Shared/Widget.xcstrings": {},
              "App/InfoPlist.xcstrings": {}, "LiveActivity/InfoPlist.xcstrings": {}}
    done, missing = set(), {}
    for key in sorted((set(old) | set(new)) & (code | set(INFO_PLIST))):
        rows, before = new.get(key) or old[key], old.get(key) if key in new else None
        locs = {}
        for col, lang in LANGUAGES:
            text = localization(key, rows, col, lang)
            if text is None:
                missing.setdefault(key, []).append(lang)
                text = localization(key, before, col, lang, "needs_review") if before else None
            if text is not None:
                locs[lang] = text
        if key not in missing:
            done.add(key)
        if key in INFO_PLIST:
            where, name = INFO_PLIST[key]
            path = "App/InfoPlist.xcstrings" if where == "app" else "LiveActivity/InfoPlist.xcstrings"
        else:
            # as `Phrase.table`
            path, name = "Shared/Widget.xcstrings" if key.startswith(("w.", "n.", "notif.")) else "App/Localizable.xcstrings", key
        note = comment(key, rows)
        tables[path][name] = {"comment": f"{key}: {note}" if key in INFO_PLIST else note, "extractionState": "manual", "localizations": locs}
    forgotten = {k: v for k, v in missing.items() if k not in waiting or "it" in v}
    if forgotten:
        sys.exit(f"mancano traduzioni (o la riga in in_attesa.txt): {forgotten}")
    if waiting - set(missing):
        sys.exit(f"da togliere da in_attesa.txt, tradotti o non più usati: {sorted(waiting - set(missing))}")
    print(f"in attesa di traduzione: {len(missing)}")
    return tables


def write(path, strings):
    catalog = {"sourceLanguage": "it", "strings": strings, "version": "1.0"}
    # same format Xcode uses to save catalogs, so it does not rewrite them on opening
    text = json.dumps(catalog, ensure_ascii=False, indent=2, sort_keys=True, separators=(",", " : "))
    (ROOT / path).write_text(text + "\n", encoding="utf-8")
    print(f"{path}: {len(strings)} chiavi")


if __name__ == "__main__":
    for path, strings in build().items():
        write(path, strings)
