#!/usr/bin/env python3
"""
Guardia bande D1/D3 - griglia 0,25 e vocabolario chiuso delle bande.

Le dimensioni interpretative dell'esperimento, D1 (chiarezza argomentativa) e D3 (stabilita'
dottrinale percepita), sono valutate per BANDE, ciascuna con un valore-ancora fisso. Il paper
di riferimento afferma che "ogni banda vale 0,25": questa guardia lo impone sui dati, tenendo
allineate tre fonti:

  1. docs/rubriche-D1-D3.md   - le tabelle D1 e D3 (banda -> valore-ancora): l'unica fonte leggibile;
  2. tei/header/...teiHeader  - gli elenchi xenoData "clarity_band" (D1) e "doctrinal_stability" (D3);
  3. logs/D1-D3.tsv           - i valori di banda realmente usati (D1_lem/D1_rdg, D3_lem/D3_rdg)
                                 e gli scarti dD1/dD3.

Controlli (fallisce exit 1 su qualunque violazione):
  A. GRIGLIA - per D1 e per D3 le ancore sono quattro, distinte, decrescenti, comprese in [0,1]
     e a PASSO COSTANTE 0,25 (es. 0.90 - 0.65 - 0.40 - 0.15). E' il senso di "ogni banda vale 0,25".
     Ogni riga della tabella deve essere leggibile e ogni banda compare una sola volta.
  B. HEADER == RUBRICA - clarity_band coincide con le bande D1 della rubrica; doctrinal_stability
     con quelle D3 (stessi nomi, stesso numero).
  C. TSV nel vocabolario - ogni D1_lem/D1_rdg e' una banda D1 (o vuoto); ogni D3_lem/D3_rdg e'
     una banda D3 (o vuoto). Righe con meno colonne dell'intestazione, colonne ripetute
     nell'intestazione e TSV senza righe di dati sono errori.
  D. ARITMETICA degli scarti - dove lem e rdg sono entrambi presenti, dD == ancora(rdg) - ancora(lem)
     (ciascuno multiplo di 0,25). Verifica che gli scarti registrati rispettino la griglia.

Nessuna dipendenza esterna (solo stdlib): rubrica e TSV come testo, header via regex sugli elenchi.

Uso:
  python3 rubriche_bands_guard.py [RUBRICHE_MD] [HEADER_XML] [D1D3_TSV]
default:
  RUBRICHE_MD = docs/rubriche-D1-D3.md
  HEADER_XML  = tei/header/castello-anima-teiHeader.xml
  D1D3_TSV    = logs/D1-D3.tsv
"""
import sys, re

RUBRICHE = sys.argv[1] if len(sys.argv) > 1 else "docs/rubriche-D1-D3.md"
HEADER   = sys.argv[2] if len(sys.argv) > 2 else "tei/header/castello-anima-teiHeader.xml"
D1D3     = sys.argv[3] if len(sys.argv) > 3 else "logs/D1-D3.tsv"

STEP = 0.25
EPS = 1e-9
N_BANDS = 4

errors = []


def read(path):
    try:
        return open(path, encoding="utf-8").read()
    except Exception as e:
        print(f"::error::Lettura fallita ({path}): {e}")
        sys.exit(1)


# --------------------------------------------------------------- (A) rubrica -> ancore
def parse_rubric_table(text, header_marker):
    """Dalla sezione '## <header_marker>' estrae {banda: valore} dalle righe `| **banda** | 0.xx | ...`."""
    lines = text.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if ln.strip().startswith("## " + header_marker):
            start = i
            break
    if start is None:
        return None
    bands = {}
    row = re.compile(r"^\|\s*\*{0,2}([a-zA-Zàèéìòù]+)\*{0,2}\s*\|\s*(-?[0-9]+(?:[.,][0-9]+)?)\s*\|")
    in_table = False
    for ln in lines[start + 1:]:
        s = ln.strip()
        if s.startswith("## "):      # sezione successiva
            break
        if not s.startswith("|"):
            if bands or in_table:    # la prima tabella della sezione e' finita
                break
            continue
        if not in_table:             # riga d'intestazione della tabella
            in_table = True
            continue
        if re.fullmatch(r"[|:\-\s]+", s):   # separatore |:---|:--:|
            continue
        m = row.match(s)
        if not m:
            errors.append(f"[A] {header_marker}: riga della tabella non leggibile: {s[:80]!r}")
            continue
        if m.group(1) in bands:
            errors.append(f"[A] {header_marker}: banda '{m.group(1)}' ripetuta nella tabella")
            continue
        bands[m.group(1)] = float(m.group(2).replace(",", "."))
    return bands or None


def check_grid(name, bands):
    """Quattro ancore distinte, decrescenti, in [0,1], a passo costante 0,25."""
    if not bands:
        errors.append(f"[A] {name}: tabella bande non trovata o vuota nella rubrica")
        return
    if len(bands) != N_BANDS:
        errors.append(f"[A] {name}: {len(bands)} bande {sorted(bands)} (attese {N_BANDS})")
    out = {b: v for b, v in bands.items() if not 0.0 <= v <= 1.0}
    if out:
        errors.append(f"[A] {name}: ancore fuori da [0,1] {sorted(out.items())}")
    vals = sorted(bands.values(), reverse=True)
    if len(set(vals)) != len(vals):
        errors.append(f"[A] {name}: valori-ancora duplicati {sorted(bands.items())}")
        return
    diffs = [round(vals[i] - vals[i + 1], 10) for i in range(len(vals) - 1)]
    bad = [d for d in diffs if abs(d - STEP) > EPS]
    if bad:
        errors.append(f"[A] {name}: ancore {vals} non su griglia 0,25 "
                      f"(passi {diffs}; atteso {STEP} costante)")


# --------------------------------------------------------------- (B) header -> elenchi
def parse_header_list(text, key):
    m = re.search(r'"' + re.escape(key) + r'"\s*:\s*\[([^\]]*)\]', text)
    if not m:
        return None
    return [t.strip().strip('"').strip() for t in m.group(1).split(",") if t.strip()]


def check_header(name, header_list, rubric_bands):
    if header_list is None:
        errors.append(f"[B] {name}: elenco non trovato nel teiHeader (xenoData)")
        return
    hs, rs = set(header_list), set(rubric_bands or [])
    if len(hs) != len(header_list):
        dup = sorted({h for h in header_list if header_list.count(h) > 1})
        errors.append(f"[B] {name}: nomi ripetuti nell'elenco del teiHeader {dup}")
    if hs != rs:
        errors.append(f"[B] {name}: teiHeader {sorted(hs)} != rubrica {sorted(rs)} "
                      f"(solo_header={sorted(hs - rs)} solo_rubrica={sorted(rs - hs)})")


# --------------------------------------------------------------- MAIN
rub = read(RUBRICHE)
d1 = parse_rubric_table(rub, "D1")
d3 = parse_rubric_table(rub, "D3")

check_grid("D1", d1)
check_grid("D3", d3)

hdr = read(HEADER)
check_header("clarity_band/D1", parse_header_list(hdr, "clarity_band"), d1)
check_header("doctrinal_stability/D3", parse_header_list(hdr, "doctrinal_stability"), d3)

# (C)+(D) sul TSV
tsv = read(D1D3).splitlines()
if not tsv:
    errors.append(f"[C] {D1D3} vuoto")
else:
    head = tsv[0].split("\t")
    col = {name: i for i, name in enumerate(head)}
    need = ["D1_lem", "D1_rdg", "dD1", "D3_lem", "D3_rdg", "dD3"]
    if len(col) != len(head):
        dup = sorted({h for h in head if head.count(h) > 1})
        errors.append(f"[C] {D1D3}: colonne ripetute nell'intestazione {dup}")
    missing = [c for c in need if c not in col]
    if missing:
        errors.append(f"[C] {D1D3}: colonne mancanti {missing}")
    else:
        d1set = set(d1 or {})
        d3set = set(d3 or {})

        def fval(s):
            s = (s or "").strip().replace(",", ".")
            if s in ("", "n/a"):
                return None
            try:
                v = float(s)
            except ValueError:
                return "ERR"
            return v if abs(v) != float("inf") and v == v else "ERR"   # NaN/inf non sono scarti

        n_rows = n_arith = 0
        for ln in tsv[1:]:
            if not ln.strip():
                continue
            c = ln.split("\t")
            loc = c[col["locus_id"]] if "locus_id" in col and len(c) > col["locus_id"] else "?"
            if len(c) < len(head):
                errors.append(f"[C] {loc}: riga con {len(c)} colonne, l'intestazione ne ha {len(head)}")
                continue
            n_rows += 1
            # (C) bande nel vocabolario
            for cl, allowed, dim in (("D1_lem", d1set, "D1"), ("D1_rdg", d1set, "D1"),
                                     ("D3_lem", d3set, "D3"), ("D3_rdg", d3set, "D3")):
                v = (c[col[cl]] or "").strip()
                if v and v not in allowed:
                    errors.append(f"[C] {loc}: {cl}=\"{v}\" non fra le bande {dim} {sorted(allowed)}")
            # (D) aritmetica dello scarto
            for lem_c, rdg_c, dd_c, anchors, dim in (
                    ("D1_lem", "D1_rdg", "dD1", d1 or {}, "D1"),
                    ("D3_lem", "D3_rdg", "dD3", d3 or {}, "D3")):
                lem = (c[col[lem_c]] or "").strip()
                rdg = (c[col[rdg_c]] or "").strip()
                dd = fval(c[col[dd_c]])
                if lem in anchors and rdg in anchors:
                    if dd == "ERR":
                        errors.append(f"[D] {loc}: {dd_c} non numerico")
                    elif dd is None:
                        errors.append(f"[D] {loc}: {lem_c}/{rdg_c} presenti ma {dd_c} vuoto")
                    else:
                        atteso = round(anchors[rdg] - anchors[lem], 10)
                        if abs(dd - atteso) > EPS:
                            errors.append(f"[D] {loc}: {dd_c}={dd:+.2f} != ancora({rdg})-ancora({lem})"
                                          f"={atteso:+.2f}")
                        else:
                            n_arith += 1
        if n_rows == 0 and not any("[C]" in e for e in errors):
            errors.append(f"[C] {D1D3}: nessuna riga di dati")

if errors:
    print(f"::error::Guardia bande D1/D3: {len(errors)} violazioni.")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print(f"Guardia bande D1/D3 superata: griglia 0,25 su D1 {sorted((d1 or {}).values(), reverse=True)} "
      f"e D3 {sorted((d3 or {}).values(), reverse=True)}; clarity_band e doctrinal_stability allineati "
      f"alla rubrica; {n_rows} righe di D1-D3.tsv entro le bande, {n_arith} scarti verificati sulla griglia.")
