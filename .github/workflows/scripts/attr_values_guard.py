#!/usr/bin/env python3
"""
Guardia valori d'attributo - tabella "Valori ammessi" della guida (teiText-guida-codifica.md, 2.1).

Verifica che gli attributi a vocabolario chiuso del teiText usino SOLO i valori dichiarati nella
guida. E' il gemello di note_type_guard.py per tutti gli altri attributi della tabella 2.1:
se e' dichiarato "ammette solo i valori elencati", qui lo si impone davvero.

Ambito: solo il teiText (variants/ ha le sue convenzioni e la sua guardia crossref). Gli attributi
sono opzionali: la guardia segnala un valore FUORI lista, non l'assenza dell'attributo.

ALLOWED rispecchia la tabella 2.1 della guida: le due fonti vanno tenute allineate (la guida e'
la documentazione, questa guardia l'enforcement). Un valore nuovo va aggiunto in entrambe.

Fallisce (exit 1) elencando ogni (elemento/@attributo = valore) non ammesso.

Uso:
  python3 attr_values_guard.py [TEXT_XML]
default:
  TEXT_XML = tei/text/castello-anima-teiText.xml
"""
import sys
from lxml import etree

TEI = "http://www.tei-c.org/ns/1.0"
def q(t): return "{%s}%s" % (TEI, t)

TEXT = sys.argv[1] if len(sys.argv) > 1 else "tei/text/castello-anima-teiText.xml"

PLACE = {"above", "below", "inline", "margin", "interlinear", "interlinear-above",
         "supralinear", "infralinear", "margin-left", "margin-right", "margin-bottom", "bottom"}
MAT   = {"illegible", "damage", "ink-fade", "abrasion", "binding", "hole", "stain",
         "trimmed", "cancelled"}
CHAIN = {"tema", "stato", "metafora", "allegoria"}
UNIT  = {"char", "chars", "word", "words", "line", "lines"}

# (elemento, attributo) -> set di valori ammessi (tabella 2.1 della guida)
ALLOWED = {
    ("div", "type"):      {"book", "preface", "proem", "chapter", "section", "sub-section"},
    ("add", "type"):      {"correction", "substitution", "addition", "integration", "punctuation"},
    ("del", "type"):      {"correction", "deletion", "substitution", "integration", "punctuation"},
    ("add", "place"):     PLACE,
    ("del", "place"):     PLACE,
    ("del", "rend"):      {"strikethrough", "erased", "overwritten", "expunged", "crossed"},
    ("gap", "reason"):    MAT,
    ("unclear", "reason"): MAT,
    ("gap", "unit"):      UNIT,
    ("supplied", "unit"): UNIT,
    ("supplied", "reason"): {"hole", "damage", "stain", "illegible",
                             "omitted", "editorial", "heading-omitted"},
    ("app", "type"):      {"substitution", "addition", "deletion", "transposition", "variant"},
    ("rdg", "type"):      {"authorial", "external"},
    ("rdg", "cause"):     {"correction", "clarification", "orthodoxy",
                           "attenuation", "precision", "amplification"},
    ("hi", "rend"):       {"italic", "underline", "superscript", "sub", "larger", "spaced", "rubric", "bold"},
    ("fw", "type"):       {"header", "footer", "pageNum", "sig", "catch"},
    ("fw", "place"):      {"bottom-right", "top", "top-centre", "bottom", "margin-left"},
    ("seg", "type"):      {"indicatio"},
    ("head", "type"):     {"main", "sub"},
    ("standOff", "type"): {"impact-index", "rhetorical-figures", "semantic-focus", "semantic-chains"},
    ("spanGrp", "type"):  {"figura", "focus"},
    ("interpGrp", "type"): {"figura-retorica", "area-concettuale"},
    ("linkGrp", "type"):  CHAIN,
    ("link", "type"):     CHAIN,
}
CERT = {"low", "medium", "high"}  # attributo globale

try:
    doc = etree.parse(TEXT)
except Exception as e:
    print(f"::error::Parsing fallito ({TEXT}): {e}")
    sys.exit(1)

errors = []
n_checked = 0
for el in doc.iter():
    if not isinstance(el.tag, str) or not el.tag.startswith("{" + TEI + "}"):
        continue
    name = el.tag.split("}", 1)[1]
    for (en, an), allowed in ALLOWED.items():
        if name == en:
            v = el.get(an)
            if v is not None:
                n_checked += 1
                if v not in allowed:
                    errors.append(f"<{en} @{an}=\"{v}\"> non ammesso")
    cv = el.get("cert")
    if cv is not None:
        n_checked += 1
        if cv not in CERT:
            errors.append(f"<{name} @cert=\"{cv}\"> non ammesso")

if errors:
    # deduplica mantenendo l'ordine
    seen, uniq = set(), []
    for e in errors:
        if e not in seen:
            seen.add(e); uniq.append(e)
    print(f"::error::Guardia valori d'attributo (2.1): {len(uniq)} valori fuori vocabolario.")
    for e in uniq[:100]:
        print(f"  - {e}")
    if len(uniq) > 100:
        print(f"  ... e altri {len(uniq) - 100}.")
    sys.exit(1)

print(f"Guardia valori d'attributo superata: {n_checked} attributi controllati, "
      f"tutti entro i vocabolari della guida (2.1).")
