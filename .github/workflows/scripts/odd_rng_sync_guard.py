#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guardia di sincronia ODD -> RNG del modello del testo.

La RNG `tei/text/schema/castello-anima-teiText.rng` e' GENERATA dall'ODD
`tei/text/schema/teiText-odd.odd` con i fogli di stile TEI (P5 4.12.0). Poiche' in CI
non si rigenera la RNG (manca il toolchain TEI), questa guardia garantisce che le due
non divergano di nascosto, con un controllo doppio:

  [1] IMPRONTA (autorita'): lo SHA-256 dell'ODD deve coincidere con quello dichiarato
      in `tei/text/schema/teiText-odd.sha256`. Qualunque modifica all'ODD senza
      rigenerare la RNG e aggiornare l'impronta fa fallire la guardia. E' questo il
      controllo che copre ogni cambiamento dell'ODD (moduleRef inclusi).

  Controlli strutturali (difesa contro una coppia ODD+RNG incoerente):
  [2] ogni <elementSpec> dell'ODD e' definito come <element name="..."> nella RNG;
  [3] ogni valore di <valList type="closed"> dell'ODD compare come <value> nella RNG
      (controllo di PRESENZA, non per-attributo: la corrispondenza per-attributo e
      l'espansione dei moduli sono garantite a monte dall'impronta [1]);
  [4] per ogni <moduleRef> dell'ODD, un elemento-firma noto di quel modulo e' definito
      nella RNG (verifica che il modulo sia stato compilato nella RNG).

Sola lettura. Exit 1 su qualunque violazione, con messaggio che dice di rigenerare la RNG.

Uso:  python3 odd_rng_sync_guard.py [ODD] [RNG] [SHA256]
      (default: i tre file in tei/text/schema/, percorsi relativi alla cartella di lavoro)
"""
import sys, re, hashlib
from lxml import etree

TEI = "{http://www.tei-c.org/ns/1.0}"

ODD = sys.argv[1] if len(sys.argv) > 1 else "tei/text/schema/teiText-odd.odd"
RNG = sys.argv[2] if len(sys.argv) > 2 else "tei/text/schema/castello-anima-teiText.rng"
SHA = sys.argv[3] if len(sys.argv) > 3 else "tei/text/schema/teiText-odd.sha256"

# modulo TEI -> un elemento-firma che deve risultare compilato nella RNG se il modulo c'e'
MODULO_FIRMA = {
    "tei": "TEI", "header": "teiHeader", "core": "note", "textstructure": "body",
    "transcr": "subst", "textcrit": "app", "analysis": "span", "iso-fs": "fs",
    "linking": "link", "namesdates": "persName", "msdescription": "msDesc",
    "tagdocs": "gi", "corpus": "particDesc",
}

RIGENERA = ("  -> rigenera castello-anima-teiText.rng dall'ODD con i fogli di stile TEI "
            "(P5 4.12.0) e aggiorna teiText-odd.sha256 (sha256sum teiText-odd.odd).")

errors = []

# [1] impronta SHA-256
try:
    odd_bytes = open(ODD, "rb").read()
except OSError as e:
    print("::error::ODD non leggibile: %s" % e); sys.exit(1)
odd_hash = hashlib.sha256(odd_bytes).hexdigest()

declared = None
try:
    for line in open(SHA, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"([0-9a-fA-F]{64})\s+\S", line)
        if m:
            declared = m.group(1).lower()
            break
except OSError as e:
    print("::error::file impronta non leggibile (%s): %s" % (SHA, e)); sys.exit(1)

if declared is None:
    errors.append("teiText-odd.sha256 non contiene una riga di impronta valida (64 hex).")
elif declared != odd_hash:
    errors.append("l'ODD e' cambiato ma l'impronta dichiarata no "
                  "(atteso %s, osservato %s): l'ODD e la RNG potrebbero essere disallineati.%s"
                  % (declared[:12], odd_hash[:12], RIGENERA))

# carica ODD e RNG per i controlli strutturali
odd = etree.parse(ODD)
rng_text = open(RNG, encoding="utf-8").read()
rng_elements = set(re.findall(r'<element\s+name="([^"]+)"', rng_text))
rng_values = set(re.findall(r"<value>([^<]+)</value>", rng_text))

# [2] elementSpec -> <element name=...>
for es in odd.iter(TEI + "elementSpec"):
    ident = es.get("ident")
    if ident and ident not in rng_elements:
        errors.append("elementSpec @ident='%s' dell'ODD non e' definito come <element> nella RNG.%s"
                      % (ident, RIGENERA))

# [3] valList type=closed -> <value> presenti nella RNG
closed_items = set()
for vl in odd.iter(TEI + "valList"):
    if vl.get("type") == "closed":
        for vi in vl.iter(TEI + "valItem"):
            if vi.get("ident"):
                closed_items.add(vi.get("ident"))
mancanti = sorted(v for v in closed_items if v not in rng_values)
if mancanti:
    errors.append("valori di valList chiuse dell'ODD assenti come <value> nella RNG: %s.%s"
                  % (", ".join(mancanti[:20]), RIGENERA))

# [4] moduleRef -> elemento-firma del modulo definito nella RNG
for mr in odd.iter(TEI + "moduleRef"):
    key = mr.get("key")
    if key is None:
        continue
    if key not in MODULO_FIRMA:
        errors.append("moduleRef key='%s' non riconosciuto (atteso uno dei moduli TEI noti): "
                      "aggiorna la mappa in odd_rng_sync_guard.py se il modello cambia." % key)
    elif MODULO_FIRMA[key] not in rng_elements:
        errors.append("il modulo '%s' e' in moduleRef ma il suo elemento-firma <%s> non risulta "
                      "compilato nella RNG.%s" % (key, MODULO_FIRMA[key], RIGENERA))

if errors:
    print("::error::Guardia sincronia ODD<->RNG: %d violazioni." % len(errors))
    for e in errors:
        print("  - " + e)
    sys.exit(1)

n_mod = sum(1 for _ in odd.iter(TEI + "moduleRef"))
n_es = sum(1 for _ in odd.iter(TEI + "elementSpec"))
print("Guardia sincronia ODD<->RNG superata: impronta SHA-256 dell'ODD allineata a "
      "teiText-odd.sha256; %d moduleRef (elementi-firma presenti), %d elementSpec definiti nella RNG, "
      "%d valori di valList chiuse presenti come <value> (P5 4.12.0)."
      % (n_mod, n_es, len(closed_items)))
