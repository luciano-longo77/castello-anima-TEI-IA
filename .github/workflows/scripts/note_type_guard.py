#!/usr/bin/env python3
"""
Guardia note/@type - vocabolario chiuso delle note.

Verifica che OGNI <note> del teiText e del teiHeader porti un @type e che il valore
sia fra quelli AMMESSI. La lista ammessa NON e' cablata qui: viene letta dalla tabella
"Valori ammessi" della guida (docs/teiText-guida-codifica.md), riga `note/@type`, che
resta l'unica fonte di verita' (come la Guardia E1 fa con la tassonomia). Cosi' guida e
codifica non possono divergere.

Fallisce (exit 1) se:
  - la riga `note/@type` non si trova nella guida, o e' vuota;
  - una <note> non ha @type;
  - una <note> ha un @type fuori dalla lista ammessa.

Uso:
  python3 note_type_guard.py [TEXT_XML] [HEADER_XML] [GUIDA_MD]
default:
  TEXT_XML   = tei/text/castello-anima-teiText.xml
  HEADER_XML = tei/header/castello-anima-teiHeader.xml
  GUIDA_MD   = docs/teiText-guida-codifica.md
"""
import sys, re
from lxml import etree

NS = {"t": "http://www.tei-c.org/ns/1.0"}

TEXT   = sys.argv[1] if len(sys.argv) > 1 else "tei/text/castello-anima-teiText.xml"
HEADER = sys.argv[2] if len(sys.argv) > 2 else "tei/header/castello-anima-teiHeader.xml"
GUIDA  = sys.argv[3] if len(sys.argv) > 3 else "docs/teiText-guida-codifica.md"

def allowed_from_guida(path):
    """Estrae i valori ammessi dalla riga `note/@type` della tabella della guida."""
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except Exception as e:
        print(f"::error::Lettura guida fallita ({path}): {e}")
        sys.exit(1)
    for ln in lines:
        if "`note/@type`" in ln and "|" in ln:
            toks = re.findall(r"`([^`]+)`", ln)
            vals = [t for t in toks if t != "note/@type"]
            return set(vals)
    return None

allowed = allowed_from_guida(GUIDA)
if not allowed:
    print(f"::error::Riga `note/@type` non trovata (o vuota) nella guida {GUIDA}: "
          "impossibile determinare il vocabolario ammesso.")
    sys.exit(1)

errors = []
n_notes = 0
for path, label in ((TEXT, "teiText"), (HEADER, "teiHeader")):
    try:
        doc = etree.parse(path)
    except Exception as e:
        print(f"::error::Parsing fallito ({path}): {e}")
        sys.exit(1)
    for note in doc.iter("{http://www.tei-c.org/ns/1.0}note"):
        n_notes += 1
        t = note.get("type")
        snippet = " ".join("".join(note.itertext()).split())[:50]
        if t is None or t == "":
            errors.append(f"[{label}] <note> senza @type :: {snippet!r}")
        elif t not in allowed:
            errors.append(f"[{label}] <note type=\"{t}\"> non ammesso :: {snippet!r}")

if errors:
    print(f"::error::Guardia note/@type: {len(errors)} note non conformi "
          f"(vocabolario ammesso: {len(allowed)} valori dalla guida).")
    for e in errors[:100]:
        print(f"  - {e}")
    if len(errors) > 100:
        print(f"  ... e altre {len(errors) - 100}.")
    sys.exit(1)

print(f"Guardia note/@type superata: {n_notes} <note> conformi "
      f"(ogni @type presente e fra i {len(allowed)} valori ammessi dalla guida).")
