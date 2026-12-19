#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guardia del revisionDesc - il diario editoriale del teiHeader, verificato in macchina.

Sola lettura: le voci <change> sono storia del documento e non si correggono da qui.

Controlli (exit 1 su qualunque violazione):
  1. ogni <change> ha @when, data ISO valida (AAAA, AAAA-MM o AAAA-MM-GG);
  2. le voci sono in ordine di data NON crescente (la piu' recente in testa);
  3. ogni token di @who risolve a un xml:id del teiHeader;
  4. ogni token di @ana, se presente, risolve a una <category> delle tassonomie di processo
     `fase` o `workflow` del classDecl (@ana e' facoltativo: alcune voci storiche ne sono prive);
  5. il numero di <change> coincide con ogni conteggio dichiarato in teiHeader-GUIDA.md
     («★ N <change>» e «**N `<change>`**»).
  6. ogni <?xml-model?> e <schemaRef> dei file TEI del repository punta a un file esistente
     (riferimenti locali; gli URL http(s) non sono controllati).

Strumento STANDALONE in tools/ (come conteggi_guard.py), non step di CI: non cambia il
conteggio delle guardie dichiarato in docs e paper.

Uso:
  python3 tools/revisionDesc_guard.py [HEADER_XML] [GUIDA_MD] [RADICE_REPO]
default:
  HEADER_XML  = tei/header/castello-anima-teiHeader.xml
  GUIDA_MD    = tei/header/teiHeader-GUIDA.md
  RADICE_REPO = .   (per il controllo 6; "-" per saltarlo)
"""
import sys, re, os, glob
from datetime import date
from lxml import etree

HEADER = sys.argv[1] if len(sys.argv) > 1 else "tei/header/castello-anima-teiHeader.xml"
GUIDA  = sys.argv[2] if len(sys.argv) > 2 else "tei/header/teiHeader-GUIDA.md"
ROOT   = sys.argv[3] if len(sys.argv) > 3 else "."

TEI = "{http://www.tei-c.org/ns/1.0}"
XMLID = "{http://www.w3.org/XML/1998/namespace}id"
PROCESS_TAXONOMIES = ("fase", "workflow")

errors = []


def iso_key(s):
    """'2026-07-31' -> (2026,7,31); 'AAAA-MM' e 'AAAA' ammessi; None se non valida."""
    m = re.fullmatch(r"(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", s or "")
    if not m:
        return None
    y, mo, d = int(m[1]), int(m[2] or 1), int(m[3] or 1)
    try:
        date(y, mo, d)
    except ValueError:
        return None
    return (y, int(m[2] or 0), int(m[3] or 0))


try:
    hdr = etree.parse(HEADER)
    guida = open(GUIDA, encoding="utf-8").read()
except Exception as e:
    print(f"::error::Lettura fallita: {e}")
    sys.exit(1)

ids = {e.get(XMLID) for e in hdr.iter() if isinstance(e.tag, str) and e.get(XMLID)}
cats = {c.get(XMLID) for t in hdr.iter(TEI + "taxonomy") if t.get(XMLID) in PROCESS_TAXONOMIES
        for c in t.iter(TEI + "category") if c.get(XMLID)}
changes = [c for rd in hdr.iter(TEI + "revisionDesc") for c in rd.iter(TEI + "change")]

prev = None
for i, c in enumerate(changes, 1):
    when = c.get("when")
    tag = f"<change n.{i} when={when!r}>"
    k = iso_key(when)
    if k is None:
        errors.append(f"[1] {tag}: @when assente o non ISO")
    else:
        if prev is not None and k > prev[0]:
            errors.append(f"[2] {tag} e' piu' recente della voce precedente ({prev[1]}): ordine non decrescente violato")
        prev = (k, when)
    who = (c.get("who") or "").split()
    if not who:
        errors.append(f"[3] {tag}: @who assente")
    for w in who:
        if not w.startswith("#") or w[1:] not in ids:
            errors.append(f"[3] {tag}: @who {w} non risolve a un xml:id del teiHeader")
    for a in (c.get("ana") or "").split():
        if not a.startswith("#") or a[1:] not in cats:
            errors.append(f"[4] {tag}: @ana {a} non e' una categoria fase/workflow del classDecl")

declared = [int(n) for n in re.findall(r"★\s*(\d+)\s*<change>", guida)]
declared += [int(n) for n in re.findall(r"\*\*(\d+)\s*`<change>`\*\*", guida)]
if not declared:
    errors.append(f"[5] {GUIDA}: nessun conteggio di <change> dichiarato")
for n in declared:
    if n != len(changes):
        errors.append(f"[5] {GUIDA} dichiara {n} <change>, il revisionDesc ne contiene {len(changes)}")

n_models = 0
if ROOT != "-":
    pat = re.compile(r"<\?xml-model\b(.*?)\?>|<schemaRef\b([^>]*)>", re.S)
    for f in sorted(glob.glob(os.path.join(ROOT, "**", "*.xml"), recursive=True)):
        if f"{os.sep}.git{os.sep}" in f:
            continue
        txt = open(f, encoding="utf-8", errors="replace").read()
        for m in pat.finditer(txt):
            h = re.search(r'(?:href|url)="([^"]*)"', m.group(1) or m.group(2) or "")
            if not h or re.match(r"[a-z]+:", h.group(1)):
                continue
            n_models += 1
            if not os.path.isfile(os.path.join(os.path.dirname(f), h.group(1))):
                errors.append(f"[6] {os.path.relpath(f, ROOT)}: schema {h.group(1)!r} inesistente")

if errors:
    print(f"::error::Guardia revisionDesc: {len(errors)} violazioni.")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print(f"Guardia revisionDesc superata: {len(changes)} <change> datati in ordine non crescente, "
      f"@who/@ana risolti, conteggio allineato a {GUIDA}; {n_models} riferimenti a schema locali esistenti.")
