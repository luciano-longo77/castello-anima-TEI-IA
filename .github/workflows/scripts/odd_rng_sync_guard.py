#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guardia di sincronia fra gli ODD e gli schemi derivati (testo e tassonomia).

La RNG `tei/text/schema/castello-anima-teiText.rng` e' GENERATA dall'ODD
`tei/text/schema/teiText-odd.odd` con i fogli di stile TEI (P5 4.12.0). Poiche' in CI
non si rigenera la RNG (manca il toolchain TEI), questa guardia garantisce che le due
non divergano di nascosto, con un controllo doppio:

  [1] IMPRONTE (autorita'): lo SHA-256 dell'ODD e quello della RNG devono coincidere con
      quelli dichiarati in `tei/text/schema/teiText-odd.sha256`. Una modifica all'ODD o
      alla RNG (anche a mano) che non aggiorni le impronte fa fallire la guardia.
      Lo stesso vale per ODD, RNG e Schematron della tassonomia, con le impronte in
      `tei/taxonomy/schema/taxonomy-odd.sha256`.

  Controlli strutturali, solo sul modello del testo (difesa contro una coppia ODD+RNG incoerente):
  [2] ogni <elementSpec> dell'ODD e' definito come <element name="..."> nella RNG;
  [3] ogni <valList type="closed"> di un <elementSpec> ha nella RNG gli stessi valori
      sullo stesso attributo dello stesso elemento; quella di @cert (<classSpec>) su
      ogni attributo cert della RNG;
  [4] per ogni <moduleRef> dell'ODD, un elemento-firma noto di quel modulo e' definito
      nella RNG (verifica che il modulo sia stato compilato nella RNG).

Sola lettura. Exit 1 su qualunque violazione, con messaggio che dice di rigenerare la RNG.

Uso:  python3 odd_rng_sync_guard.py [ODD] [RNG] [SHA256]
      (default: i tre file in tei/text/schema/, percorsi relativi alla cartella di lavoro;
      le impronte della tassonomia si controllano solo senza argomenti)
"""
import sys, re, os, hashlib
from lxml import etree

TEI = "{http://www.tei-c.org/ns/1.0}"

ODD = sys.argv[1] if len(sys.argv) > 1 else "tei/text/schema/teiText-odd.odd"
RNG = sys.argv[2] if len(sys.argv) > 2 else "tei/text/schema/castello-anima-teiText.rng"
SHA = sys.argv[3] if len(sys.argv) > 3 else "tei/text/schema/teiText-odd.sha256"
TAX = "tei/taxonomy/schema/"

# modulo TEI -> un elemento-firma che deve risultare compilato nella RNG se il modulo c'e'
MODULO_FIRMA = {
    "tei": "TEI", "header": "teiHeader", "core": "note", "textstructure": "body",
    "transcr": "subst", "textcrit": "app", "analysis": "span", "iso-fs": "fs",
    "linking": "link", "namesdates": "persName", "msdescription": "msDesc",
    "tagdocs": "gi", "corpus": "particDesc",
}

RIGENERA = ("  -> rigenera castello-anima-teiText.rng dall'ODD con i fogli di stile TEI "
            "(P5 4.12.0) e aggiorna teiText-odd.sha256 "
            "(sha256sum teiText-odd.odd castello-anima-teiText.rng).")

errors = []

# [1] impronte SHA-256
CAMBIATO = {".odd": "l'ODD e' cambiato", ".rng": "la RNG e' cambiata", ".sch": "lo Schematron e' cambiato"}


def controlla_impronte(sha, files, rigenera):
    dichiarate = {}
    try:
        for line in open(sha, encoding="utf-8"):
            m = re.match(r"([0-9a-fA-F]{64})\s+(\S+)", line)
            if m:
                dichiarate[m.group(2)] = m.group(1).lower()
        osservate = {f: hashlib.sha256(open(f, "rb").read()).hexdigest() for f in files}
    except OSError as e:
        print("::error::file non leggibile: %s" % e); sys.exit(1)
    for f, h in osservate.items():
        d = dichiarate.get(os.path.basename(f))
        if d is None:
            errors.append("%s non contiene l'impronta di %s." % (sha, os.path.basename(f)))
        elif d != h:
            errors.append("%s ma l'impronta dichiarata no: %s (atteso %s, osservato %s).%s"
                          % (CAMBIATO[os.path.splitext(f)[1]], f, d[:12], h[:12], rigenera))


controlla_impronte(SHA, [ODD, RNG], RIGENERA)
if len(sys.argv) == 1:          # senza argomenti si controllano entrambi i sistemi di schemi
    controlla_impronte(TAX + "taxonomy-odd.sha256",
                       [TAX + f for f in ("taxonomy-odd.odd", "taxonomy-rng.rng", "taxonomy-sch.sch")],
                       "  -> rigenera RNG e Schematron della tassonomia dall'ODD con i fogli di stile TEI "
                       "(P5 4.12.0) e aggiorna taxonomy-odd.sha256.")

# carica ODD e RNG per i controlli strutturali
odd = etree.parse(ODD)
rng_text = open(RNG, encoding="utf-8").read()
rng_elements = set(re.findall(r'<element\s+name="([^"]+)"', rng_text))

R = "{http://relaxng.org/ns/structure/1.0}"
rng = etree.parse(RNG)
defines = {}
for d in rng.iter(R + "define"):
    defines.setdefault(d.get("name"), []).append(d)


def attr_values(node, name, seen=()):
    """Valori di ogni <attribute name=...> raggiungibile dal nodo, senza entrare negli elementi figli."""
    for c in node:
        if c.tag == R + "attribute":
            if c.get("name") == name:
                yield {v.text for v in c.iter(R + "value")}
        elif c.tag == R + "ref":
            if c.get("name") not in seen:
                for d in defines.get(c.get("name"), []):
                    yield from attr_values(d, name, seen + (c.get("name"),))
        elif isinstance(c.tag, str) and c.tag != R + "element":
            yield from attr_values(c, name, seen)


# [2] elementSpec -> <element name=...>
for es in odd.iter(TEI + "elementSpec"):
    ident = es.get("ident")
    if ident and ident not in rng_elements:
        errors.append("elementSpec @ident='%s' dell'ODD non e' definito come <element> nella RNG.%s"
                      % (ident, RIGENERA))

# [3] valList type=closed -> stessi valori sullo stesso attributo della RNG
n_liste = 0
for ad in odd.iter(TEI + "attDef"):
    vl = ad.find(TEI + "valList")
    if vl is None or vl.get("type") != "closed":
        continue
    n_liste += 1
    attesi = {vi.get("ident") for vi in vl.iter(TEI + "valItem")}
    es = next(ad.iterancestors(TEI + "elementSpec"), None)
    if es is not None:
        dove = "%s/@%s" % (es.get("ident"), ad.get("ident"))
        trovati = [v for e in rng.iter(R + "element") if e.get("name") == es.get("ident")
                   for v in attr_values(e, ad.get("ident"))]
    else:                                   # classSpec: attributo globale (@cert)
        dove = "@%s" % ad.get("ident")
        trovati = [{v.text for v in a.iter(R + "value")} for a in rng.iter(R + "attribute")
                   if a.get("name") == ad.get("ident")]
    diversi = [v for v in trovati if v != attesi]
    if diversi or not trovati:
        scarto = sorted(attesi ^ (diversi[0] if diversi else set()))
        errors.append("valList chiuse dell'ODD diverse nella RNG: %s (scarto: %s).%s"
                      % (dove, ", ".join(scarto), RIGENERA))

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
print("Guardia sincronia ODD<->RNG superata: impronte SHA-256 allineate (%s); "
      "%d moduleRef (elementi-firma presenti), %d elementSpec definiti nella RNG, "
      "%d valList chiuse identiche attributo per attributo (P5 4.12.0)."
      % ("testo e tassonomia" if len(sys.argv) == 1 else "testo", n_mod, n_es, n_liste))
