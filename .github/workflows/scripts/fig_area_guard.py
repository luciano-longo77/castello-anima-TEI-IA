#!/usr/bin/env python3
"""
Guardia fig/area - risoluzione TIPIZZATA dei puntatori #fig-* e #area-* nel teiText.

L'attributo @ana usa, oltre alle categorie della tassonomia, i vocabolari locali degli strati
stand-off: le figure retoriche (#fig-*) e le aree concettuali (#area-*). La Guardia E2 verifica
che ogni token @ana risolva a QUALCHE xml:id del testo; questa guardia aggiunge il controllo
SEMANTICO che E2 non fa:

  1. ogni #fig-* referenziato risolve a un <interp xml:id="fig-*"> dentro <standOff type="rhetorical-figures">;
  2. ogni #area-* referenziato risolve a un <interp xml:id="area-*"> dentro <standOff type="semantic-focus">;
  3. coerenza dei gruppi: uno <span> del <spanGrp type="figura"> punta solo a #fig-*, uno del
     <spanGrp type="focus"> solo a #area-*.

Fallisce (exit 1) su una qualunque di queste tre violazioni. Gli id DEFINITI ma mai referenziati
(orfani) sono invece solo SEGNALATI (warning non bloccante): un vocabolario di figure/aree puo'
legittimamente dichiarare voci non ancora istanziate nel campione.

Uso:
  python3 fig_area_guard.py [TEXT_XML]
default:
  TEXT_XML = tei/text/castello-anima-teiText.xml
"""
import sys
from lxml import etree

TEI = "http://www.tei-c.org/ns/1.0"
def q(t): return "{%s}%s" % (TEI, t)
XMLID = "{http://www.w3.org/XML/1998/namespace}id"

TEXT = sys.argv[1] if len(sys.argv) > 1 else "tei/text/castello-anima-teiText.xml"

LAYER = {"fig": "rhetorical-figures", "area": "semantic-focus"}
GROUP = {"fig": "figura", "area": "focus"}

def kind(xid):
    if xid.startswith("fig-"):  return "fig"
    if xid.startswith("area-"): return "area"
    return None

def ancestor_type(el, name):
    """@type del piu' vicino antenato <name>, o None."""
    p = el.getparent()
    while p is not None:
        if p.tag == q(name):
            return p.get("type")
        p = p.getparent()
    return None

try:
    doc = etree.parse(TEXT)
except Exception as e:
    print(f"::error::Parsing fallito ({TEXT}): {e}")
    sys.exit(1)

# definizioni: xml:id fig-/area- -> @type dello <standOff> che lo contiene
defs = {}
for ip in doc.iter(q("interp")):
    xid = ip.get(XMLID)
    if xid and kind(xid):
        defs[xid] = ancestor_type(ip, "standOff")

errors = []
referenced = set()
n_refs = 0
for sp in doc.iter(q("span")):
    grp = ancestor_type(sp, "spanGrp")
    for tok in (sp.get("ana") or "").split():
        if not (tok.startswith("#fig-") or tok.startswith("#area-")):
            continue
        rid = tok[1:]
        k = kind(rid)
        n_refs += 1
        referenced.add(rid)
        # (1-2) risoluzione tipizzata
        if rid not in defs:
            errors.append(f"<span @ana> -> {tok}: id INESISTENTE (atteso <interp> in <standOff type=\"{LAYER[k]}\">)")
        elif defs[rid] != LAYER[k]:
            errors.append(f"<span @ana> -> {tok}: <interp> in <standOff type=\"{defs[rid]}\"> invece di \"{LAYER[k]}\"")
        # (3) coerenza del gruppo
        if grp != GROUP[k]:
            errors.append(f"<span @ana> -> {tok}: dentro <spanGrp type=\"{grp}\"> invece di \"{GROUP[k]}\"")

orphans = sorted(set(defs) - referenced)

if errors:
    seen, uniq = set(), []
    for e in errors:
        if e not in seen:
            seen.add(e); uniq.append(e)
    print(f"::error::Guardia fig/area: {len(uniq)} violazioni di risoluzione/coerenza.")
    for e in uniq[:100]:
        print(f"  - {e}")
    if len(uniq) > 100:
        print(f"  ... e altre {len(uniq) - 100}.")
    sys.exit(1)

if orphans:
    print(f"::warning::Guardia fig/area: {len(orphans)} id definiti ma mai referenziati (orfani): "
          + ", ".join(orphans))

n_fig = sum(1 for x in defs if x.startswith("fig-"))
n_area = sum(1 for x in defs if x.startswith("area-"))
print(f"Guardia fig/area superata: {n_fig} #fig-* + {n_area} #area-* definiti, "
      f"{len(referenced)} referenziati in {n_refs} <span>@ana, risoluzione tipizzata e gruppi coerenti.")
