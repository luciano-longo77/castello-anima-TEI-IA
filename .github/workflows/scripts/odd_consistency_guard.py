#!/usr/bin/env python3
"""
Guardia di coerenza ODD <-> guida §2.1 <-> guardie.

I vocabolari chiusi del modello vivono, per ragioni diverse, in tre punti:

  1. ODD del modello (tei/text/schema/teiText-odd.odd) - i <valList type="closed"> che,
     compilati da Roma, diventano la RNG derivata che la CI impone al documento;
  2. guida di codifica (docs/teiText-guida-codifica.md, tabella §2.1 "Vocabolari chiusi") -
     la documentazione umana, unica fonte leggibile;
  3. guardia dei valori d'attributo (.github/workflows/scripts/attr_values_guard.py) -
     la mappa ALLOWED che impone gli stessi valori sul teiText prima dello Schematron.

Questi tre elenchi DEVONO coincidere: se divergono, un valore ammesso dalla guida puo'
essere rifiutato dalla RNG, o imposto dalla guardia ma non documentato, e il modello perde
coerenza. Questa guardia confronta i tre a ogni push e fallisce (exit 1) elencando ogni
divergenza, PRIMA che la si scopra come errore di validazione a valle.

Due eccezioni, per costruzione e non per dimenticanza:
  - note/@type NON sta nella mappa ALLOWED: e' imposto da note_type_guard.py, che legge
    direttamente la riga `note/@type` della guida. Per questo attributo la guardia verifica
    solo ODD <-> guida (la guardia-note e' allineata alla guida per costruzione).
  - @cert e' un attributo GLOBALE: nell'ODD sta in un <classSpec>, nella guida nella riga
    `@cert`, nella guardia nella costante CERT. E' trattato con la chiave speciale ("*","cert").

Nessuna dipendenza esterna (solo stdlib): si parsa l'ODD con ElementTree, la guida come
testo, e la guardia-valori via AST (senza importarla, cosi' non si esegue il suo corpo ne'
si richiede lxml).

Uso:
  python3 odd_consistency_guard.py [ODD] [GUIDA_MD] [ATTR_GUARD_PY]
default:
  ODD           = tei/text/schema/teiText-odd.odd
  GUIDA_MD      = docs/teiText-guida-codifica.md
  ATTR_GUARD_PY = .github/workflows/scripts/attr_values_guard.py
"""
import sys, re, ast
import xml.etree.ElementTree as ET

TEI = "http://www.tei-c.org/ns/1.0"

ODD    = sys.argv[1] if len(sys.argv) > 1 else "tei/text/schema/teiText-odd.odd"
GUIDA  = sys.argv[2] if len(sys.argv) > 2 else "docs/teiText-guida-codifica.md"
GUARD  = sys.argv[3] if len(sys.argv) > 3 else ".github/workflows/scripts/attr_values_guard.py"

# chiave globale usata per @cert nei tre dizionari
CERT_KEY = ("*", "cert")
# attributi che la guardia-valori NON impone perche' imposti altrove (contro la sola guida)
GUARD_EXEMPT = {("note", "type")}


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


# --------------------------------------------------------------------------- ODD
def read_odd(path):
    """(elem, attr) -> set(valItem ident) per ogni <valList type='closed'> dell'ODD."""
    try:
        root = ET.parse(path).getroot()
    except Exception as e:
        fail(f"Parsing ODD fallito ({path}): {e}")
    out = {}

    def ident(el):
        return el.get("ident")

    # elementSpec -> attDef -> valList(closed)
    for espec in root.iter(f"{{{TEI}}}elementSpec"):
        e = ident(espec)
        for attdef in espec.iter(f"{{{TEI}}}attDef"):
            a = ident(attdef)
            vl = attdef.find(f"{{{TEI}}}valList")
            if vl is None or vl.get("type") != "closed":
                continue
            vals = {vi.get("ident") for vi in vl.iter(f"{{{TEI}}}valItem") if vi.get("ident")}
            if e and a and vals:
                out[(e, a)] = vals

    # classSpec att.global.responsibility -> @cert
    for cspec in root.iter(f"{{{TEI}}}classSpec"):
        if cspec.get("ident") != "att.global.responsibility":
            continue
        for attdef in cspec.iter(f"{{{TEI}}}attDef"):
            if ident(attdef) != "cert":
                continue
            vl = attdef.find(f"{{{TEI}}}valList")
            if vl is not None and vl.get("type") == "closed":
                vals = {vi.get("ident") for vi in vl.iter(f"{{{TEI}}}valItem") if vi.get("ident")}
                if vals:
                    out[CERT_KEY] = vals
    if not out:
        fail(f"Nessun <valList type='closed'> trovato nell'ODD ({path}).")
    return out


# ------------------------------------------------------------------------- GUIDA
KEY_RE = re.compile(r"`([a-z]+)/@([a-z]+)`")          # `elem/@attr`
CERT_RE = re.compile(r"`@cert`")                       # riga globale @cert
TOK_RE = re.compile(r"`([^`]+)`")                      # ogni token fra backtick


def read_guida(path):
    """(elem, attr) -> set(valori) dalla tabella §2.1 'Vocabolari chiusi'."""
    try:
        lines = open(path, encoding="utf-8").read().splitlines()
    except Exception as e:
        fail(f"Lettura guida fallita ({path}): {e}")

    # delimita la sezione 2.1 fino a "### Vocabolari aperti"
    start = end = None
    for i, ln in enumerate(lines):
        if start is None and ln.startswith("## 2.1"):
            start = i
        elif start is not None and ln.startswith("### Vocabolari aperti"):
            end = i
            break
    if start is None:
        fail(f"Sezione '## 2.1' non trovata nella guida ({path}).")
    if end is None:
        end = len(lines)

    out = {}
    for ln in lines[start:end]:
        if not ln.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        left, right = cells[0], cells[1]
        # salta intestazione e separatore
        if left in ("Attributo",) or set(left) <= set("-: "):
            continue
        keys = [(e, a) for (e, a) in KEY_RE.findall(left)]
        if CERT_RE.search(left):
            keys.append(CERT_KEY)
        if not keys:
            continue
        # valori: token fra backtick nella cella destra che NON sono chiavi o puntatori
        vals = set()
        for tok in TOK_RE.findall(right):
            if any(ch in tok for ch in "/@=#*"):
                continue
            vals.add(tok)
        if not vals:
            continue
        for k in keys:
            out[k] = set(vals)
    if not out:
        fail(f"Tabella §2.1 vuota o non riconosciuta nella guida ({path}).")
    return out


# ------------------------------------------------------------------------- GUARD
def read_guard(path):
    """(elem, attr) -> set(valori) dalla mappa ALLOWED (+ CERT) di attr_values_guard.py, via AST."""
    try:
        tree = ast.parse(open(path, encoding="utf-8").read())
    except Exception as e:
        fail(f"Parsing guardia-valori fallito ({path}): {e}")

    env = {}      # Name -> set(str)  (PLACE, MAT, UNIT, CERT, ...)
    allowed = None

    def as_strset(node):
        if isinstance(node, ast.Set):
            s = set()
            for el in node.elts:
                if isinstance(el, ast.Constant) and isinstance(el.value, str):
                    s.add(el.value)
                else:
                    return None
            return s
        if isinstance(node, ast.Name):
            return set(env.get(node.id, set()))
        return None

    for stmt in tree.body:
        if not isinstance(stmt, ast.Assign) or len(stmt.targets) != 1:
            continue
        tgt = stmt.targets[0]
        if not isinstance(tgt, ast.Name):
            continue
        name = tgt.id
        if name == "ALLOWED" and isinstance(stmt.value, ast.Dict):
            allowed = stmt.value
        else:
            s = as_strset(stmt.value)
            if s is not None:
                env[name] = s

    if allowed is None:
        fail(f"Dizionario ALLOWED non trovato nella guardia-valori ({path}).")

    out = {}
    for k, v in zip(allowed.keys, allowed.values):
        if not (isinstance(k, ast.Tuple) and len(k.elts) == 2
                and all(isinstance(e, ast.Constant) for e in k.elts)):
            fail("Chiave di ALLOWED non nella forma (\"elem\",\"attr\").")
        key = (k.elts[0].value, k.elts[1].value)
        vals = as_strset(v)
        if vals is None:
            fail(f"Valore di ALLOWED per {key} non risolvibile staticamente.")
        out[key] = vals
    if "CERT" in env:
        out[CERT_KEY] = set(env["CERT"])
    return out


# --------------------------------------------------------------------------- MAIN
def label(k):
    e, a = k
    return f"@{a} (globale)" if e == "*" else f"{e}/@{a}"


def main():
    odd = read_odd(ODD)
    guida = read_guida(GUIDA)
    guard = read_guard(GUARD)

    errors = []
    keys = sorted(set(odd) | set(guida) | set(guard), key=lambda k: (k[1], k[0]))

    for k in keys:
        g = guida.get(k)
        o = odd.get(k)
        r = guard.get(k)

        # la guida e' la documentazione di riferimento: ogni vocabolario chiuso deve esserci
        if g is None:
            srcs = []
            if o is not None: srcs.append("ODD")
            if r is not None: srcs.append("guardia")
            errors.append(f"{label(k)}: presente in {'+'.join(srcs)} ma ASSENTE nella guida §2.1")
            continue

        # ODD vs guida
        if o is None:
            errors.append(f"{label(k)}: nella guida ma ASSENTE nell'ODD (valList mancante)")
        elif o != g:
            errors.append(f"{label(k)}: ODD != guida  manca_in_ODD={sorted(g - o)} "
                          f"in_piu_in_ODD={sorted(o - g)}")

        # guardia vs guida (salvo eccezioni imposte altrove)
        if k in GUARD_EXEMPT:
            continue
        if r is None:
            errors.append(f"{label(k)}: nella guida ma ASSENTE nella guardia attr_values (ALLOWED)")
        elif r != g:
            errors.append(f"{label(k)}: guardia != guida  manca_in_guardia={sorted(g - r)} "
                          f"in_piu_in_guardia={sorted(r - g)}")

    if errors:
        print(f"::error::Coerenza ODD/guida/guardie: {len(errors)} divergenze.")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    n_cert = 1 if CERT_KEY in guida else 0
    print(f"Guardia coerenza ODD/guida/guardie superata: "
          f"{len(guida) - n_cert} vocabolari chiusi + @cert allineati "
          f"fra ODD, guida §2.1 e guardia dei valori "
          f"(note/@type verificato ODD<->guida, imposto da note_type_guard).")


if __name__ == "__main__":
    main()
