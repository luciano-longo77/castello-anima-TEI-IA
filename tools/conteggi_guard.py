#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guardia dei conteggi - i numeri canonici del corpus, verificati in macchina.

La documentazione e il paper affermano in prosa una serie di numeri-chiave
(«946 <seg>», «944 unita'», «944 <fs>», «41 <cit>», «199 <linkGrp>: Libro I 40, II 46, III 113»,
«409 figure retoriche», «1011 fuochi semantici»). Sono affermazioni VERE oggi, ma
scritte a mano: nulla impedisce che una modifica al corpus le faccia divergere
SENZA far fallire la pipeline (ne' RelaxNG ne' Schematron contano gli elementi).
E' la stessa classe di refuso - un numero in prosa che non torna piu' - gia'
intercettata a mano durante l'audit.

Questa guardia rende quei numeri MACCHINA-VERIFICABILI: ricava i conteggi dal
teiText (teiHeader incluso via xi:include) e li confronta con le costanti canoniche
dichiarate qui sotto. Se il corpus cambia, la guardia diventa ROSSA e obbliga a un
aggiornamento CONSAPEVOLE della costante *e* della prosa (docs + paper) - non a una
divergenza silenziosa.

NB - conteggio, non semantica: l'aggancio referenziale degli @ana, dei puntatori e
dell'apparato e' gia' coperto dalle altre guardie (E2, puntatori, cross-file). Qui
si contano soltanto gli elementi, con il minor numero di assunzioni possibile.

NB - e' un VERIFICATORE STANDALONE (vive in tools/, come impact_index.py e
sensitivity.py), da lanciare a mano o in un check di release. NON e' una «nona
guardia» di validate-text.yml. Se un giorno lo si vuole in CI, va aggiunto come
STEP di un workflow gia' esistente (categoria a se', come NFC / RelaxNG /
Schematron) - MAI come nuovo workflow o nuova guardia, per non intaccare il
conteggio «19 guardie / 6 workflow» dichiarato nel README e nel paper, che questa
stessa guardia verifica (script in .github/workflows/scripts/ + controlli in main.yml).

Fallisce (exit 1) elencando ogni numero divergente (atteso vs osservato).

Uso:
  python3 tools/conteggi_guard.py [TEXT_XML]
default:
  TEXT_XML = tei/text/castello-anima-teiText.xml
"""
import sys, re
from collections import Counter
from lxml import etree

XMLID = "{http://www.w3.org/XML/1998/namespace}id"

# ---------- conteggi canonici (fonte di verita' dei numeri in prosa) ----------
# Aggiornare QUI e nella prosa (docs + paper) solo a fronte di un cambiamento
# VOLUTO del corpus. La guardia esiste per impedire che divergano di nascosto.
EXPECTED = {
    "seg":                946,   # elementi <seg> con xml:id
    "unita":              944,   # unita': un segmento discontinuo (@part="I" + @part="F") conta una volta
    "fs":                 944,   # feature-structure dell'indice d'impatto (1:1 con le unita')
    "cit":                 41,   # citazioni (33 latine + 8 volgari)
    "linkGrp":            199,   # catene semantiche (totale)
    "span_rhetorical":    409,   # figure retoriche (standOff rhetorical-figures)
    "span_semantic":     1011,   # fuochi semantici (standOff semantic-focus)
}
# guardie Python (README principale, §/.github/workflows): 16 script + 3 controlli inline
# in main.yml (validate_taxonomy, validate_esempi, e1_guard); 6 file di workflow.
EXPECTED_GUARDS = {"script": 16, "inline_main": 3, "totale": 19, "workflow": 6}

# classi d'impatto e operazioni: token #impact-* e #operation-* dell'@ana, uno per unita'
EXPECTED_ANA = {
    "impact":    {"low": 716, "medium": 94, "high": 114, "critical": 20},
    "operation": {"delimitazione": 726, "precisatio": 162, "riequilibrio": 31, "declaratio": 20, "attenuatio": 5},
}

# guardie tardive per libro: unita' con un <add hand="#ink_3-dark"> di certezza almeno media,
# e quante di esse sono di classe alta o critica
EXPECTED_LATE = {"1": (0, 0), "2": (11, 2), "3": (20, 14)}

# catene per libro (Libro I / II / III), desunte dal prefisso seg-b<L> dei membri
EXPECTED_CHAINS_BY_BOOK = {"1": 40, "2": 46, "3": 113}

# Marcatori di serialià sul TESTO-LETTURA COSTITUITO (corpo del <text>; rimossi
# <rdg>, <del>, standOff e commenti; rubriche <head> TENUTE). Conteggio LESSICALE,
# criterio dichiarato (paper §3.1.3/§4.2): cioè = tutte le forme, anche senza
# accento; s'intende = SOLA FORMULA s'intende/non s'intende (presente indic.);
# mi dichiaro = performativa. Verificato sul teiText: 150 / 56 (9) / 4.
EXPECTED_SERIAL = {
    "cioe":             150,   # \bcio[èée]\b
    "s_intende":         56,   # \bs[''’]intende\b   (sola formula)
    "s_intende_negate":   9,   # \bnon\s+s['’]intende\b
    "mi_dichiaro":        4,   # \bmi\s+dichiaro\b
}


def ln(el):
    return etree.QName(el).localname


def count_spans_in_standoff(root, standoff_type):
    n = 0
    for so in root.iter():
        if isinstance(so.tag, str) and ln(so) == "standOff" and so.get("type") == standoff_type:
            n += sum(1 for e in so.iter() if isinstance(e.tag, str) and ln(e) == "span")
    return n


def reading_text(root):
    """Testo-lettura costituito: <body> con apparato risolto alla lezione a testo
    (rimossi <rdg>, <del>, <standOff>); rubriche <head> tenute. Stringa piana."""
    import copy
    body = next((e for e in root.iter()
                 if isinstance(e.tag, str) and ln(e) == "body"), root)
    b = copy.deepcopy(body)
    for el in list(b.iter()):
        if isinstance(el.tag, str) and ln(el) in ("rdg", "del", "standOff"):
            parent = el.getparent()
            if parent is not None:
                parent.remove(el)
    return re.sub(r"\s+", " ", "".join(b.itertext()))


def count_units(root):
    """Unita' di segmentazione: i <seg> con xml:id meno le parti F agganciate alla loro parte I
    (id + "-F", @next/@prev reciproci). Una parte F sganciata resta contata, e il totale non torna."""
    segs = {e.get(XMLID): e for e in root.iter()
            if isinstance(e.tag, str) and ln(e) == "seg" and e.get(XMLID)}
    def coda(i, e):
        p = segs.get((e.get("prev") or "").lstrip("#"))
        return (e.get("part") == "F" and p is not None and p.get("part") == "I"
                and i == p.get(XMLID) + "-F" and p.get("next") == "#" + i)
    return sum(not coda(i, e) for i, e in segs.items())


def count_serial(root):
    t = reading_text(root)
    AP = "['’]"
    return {
        "cioe":             len(re.findall(r"\bcio[èée]\b", t, re.I)),
        "s_intende":        len(re.findall(r"\bs" + AP + r"intende\b", t, re.I)),
        "s_intende_negate": len(re.findall(r"\bnon\s+s" + AP + r"intende\b", t, re.I)),
        "mi_dichiaro":      len(re.findall(r"\bmi\s+dichiaro\b", t, re.I)),
    }


def count_ana(root, asse):
    """Occorrenze dei valori di un asse (#impact-*, #operation-*) nell'@ana dei <seg>."""
    return Counter(t[len(asse) + 2:] for e in root.iter() if isinstance(e.tag, str) and ln(e) == "seg"
                   for t in (e.get("ana") or "").split() if t.startswith(f"#{asse}-"))


def count_late(root):
    """Per libro (dal prefisso seg-b<L>): (guardie tardive, di cui di classe alta o critica)."""
    n = {}
    for s in root.iter("{*}seg"):
        m = re.match(r"seg-b(\d)-", s.get(XMLID) or "")
        if m and s.get("ana") and any(a.get("hand") == "#ink_3-dark" and a.get("cert") != "low"
                                      for a in s.iter("{*}add")):
            t, f = n.get(m.group(1), (0, 0))
            n[m.group(1)] = (t + 1, f + bool({"#impact-high", "#impact-critical"} & set(s.get("ana").split())))
    return n


FIG2 = "docs/figure/Figura2_heatmap-impatto.html"


def mean_I(root):
    """Media di I per libro (dal prefisso seg-b<L> di fs/@corresp), con due decimali e la virgola."""
    vals = {}
    for fs in root.iter("{*}fs"):
        m = re.match(r"#seg-b(\d)-", fs.get("corresp") or "")
        num = fs.find("{*}f[@name='I']/{*}numeric")
        if m and num is not None:
            vals.setdefault("I" * int(m.group(1)), []).append(float(num.get("value")))
    return {b: f"{sum(v) / len(v):.2f}".replace(".", ",") for b, v in vals.items()}


def caption_means(html):
    """Medie dichiarate nella didascalia della Figura 2: «(I medio: I 0,35 · II 0,47 · III 0,50)»."""
    m = re.search(r"\(I medio: ([^)]*)\)", html)
    return dict(re.findall(r"\b(I{1,3}) (\d,\d+)", m.group(1))) if m else {}


def main(argv):
    path = argv[1] if len(argv) > 1 else "tei/text/castello-anima-teiText.xml"
    try:
        tree = etree.parse(path)
        tree.xinclude()                      # rende visibile l'header, come fa la CI
    except Exception as e:
        print(f"::error::Parsing/XInclude fallito: {e}")
        return 1
    root = tree.getroot()

    # ---- conteggi osservati ----
    observed = {
        "seg":             sum(1 for e in root.iter()
                               if isinstance(e.tag, str) and ln(e) == "seg" and e.get(XMLID)),
        "unita":           count_units(root),
        "fs":              sum(1 for e in root.iter()
                               if isinstance(e.tag, str) and ln(e) == "fs"),
        "cit":             sum(1 for e in root.iter()
                               if isinstance(e.tag, str) and ln(e) == "cit"),
        "linkGrp":         sum(1 for e in root.iter()
                               if isinstance(e.tag, str) and ln(e) == "linkGrp"),
        "span_rhetorical": count_spans_in_standoff(root, "rhetorical-figures"),
        "span_semantic":   count_spans_in_standoff(root, "semantic-focus"),
    }

    # catene per libro (dal prefisso dei membri dei <link>)
    chains_by_book = Counter()
    for lg in root.iter():
        if not (isinstance(lg.tag, str) and ln(lg) == "linkGrp"):
            continue
        books = set()
        for lk in lg.iter():
            if isinstance(lk.tag, str) and ln(lk) == "link":
                for tok in (lk.get("target") or "").split():
                    m = re.match(r"#?seg-b(\d)", tok)
                    if m:
                        books.add(m.group(1))
        if len(books) == 1:
            chains_by_book[next(iter(books))] += 1
        elif books:
            chains_by_book["misto:" + "".join(sorted(books))] += 1
        else:
            chains_by_book["?"] += 1

    errors = []
    for k, exp in EXPECTED.items():
        obs = observed[k]
        if obs != exp:
            errors.append(f"{k}: atteso {exp}, osservato {obs}")

    for asse, exp in EXPECTED_ANA.items():
        obs = dict(count_ana(root, asse))
        if obs != exp:
            errors.append(f"{asse}: atteso {exp}, osservato {obs}")

    late = count_late(root)
    for book, exp in EXPECTED_LATE.items():
        obs = late.get(book, (0, 0))
        if obs != exp:
            errors.append(f"guardie tardive Libro {book} (totale, alte o critiche): atteso {exp}, osservato {obs}")

    try:
        with open(FIG2, encoding="utf-8") as f:
            dich = caption_means(f.read())
    except OSError:
        dich = {}
    if dich != mean_I(root):
        errors.append(f"medie di I per libro nella didascalia di {FIG2}: dichiarate {dich}, calcolate {mean_I(root)}")

    # 1:1 unita' <-> fs (invariante forte del modello)
    if observed["unita"] != observed["fs"]:
        errors.append(f"unita'/fs: la corrispondenza 1:1 e' rotta ({observed['unita']} unita' vs {observed['fs']} fs)")

    for book, exp in EXPECTED_CHAINS_BY_BOOK.items():
        obs = chains_by_book.get(book, 0)
        if obs != exp:
            errors.append(f"catene Libro {book}: atteso {exp}, osservato {obs}")
    extra_books = {b: n for b, n in chains_by_book.items()
                   if b not in EXPECTED_CHAINS_BY_BOOK}
    if extra_books:
        errors.append(f"catene con libro imprevisto/misto: {dict(extra_books)}")
    somma = sum(EXPECTED_CHAINS_BY_BOOK.values())
    if somma != EXPECTED["linkGrp"]:
        errors.append(f"incoerenza interna delle costanti: somma per libro {somma} != linkGrp {EXPECTED['linkGrp']}")

    serial = count_serial(root)
    for k, exp in EXPECTED_SERIAL.items():
        obs = serial[k]
        if obs != exp:
            errors.append(f"serialità {k}: atteso {exp}, osservato {obs}")

    # guardie e workflow, contati sui file (percorsi relativi alla radice del repository)
    import glob, os
    wf = ".github/workflows"
    n_script = len(glob.glob(os.path.join(wf, "scripts", "*_guard.py")))
    main_yml = os.path.join(wf, "main.yml")
    n_inline = (len(re.findall(r"cat > \w+\.py <<", open(main_yml, encoding="utf-8").read()))
                if os.path.exists(main_yml) else 0)
    n_wf = len(glob.glob(os.path.join(wf, "*.yml")))
    for k, obs in (("script", n_script), ("inline_main", n_inline),
                   ("totale", n_script + n_inline), ("workflow", n_wf)):
        if obs != EXPECTED_GUARDS[k]:
            errors.append(f"guardie {k}: atteso {EXPECTED_GUARDS[k]}, osservato {obs}")

    if errors:
        print(f"::error::Guardia conteggi: {len(errors)} numero/i canonico/i divergente/i "
              f"(prosa docs+paper da riallineare o modifica non voluta del corpus).")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("Guardia conteggi superata: %d seg, %d unita' = %d fs (1:1), %d cit, %d linkGrp "
          "(Libro I %d · II %d · III %d), %d figure retoriche, %d fuochi semantici, "
          "%d guardie in %d workflow — tutti i numeri canonici combaciano con docs e paper." % (
              observed["seg"], observed["unita"], observed["fs"], observed["cit"], observed["linkGrp"],
              chains_by_book.get("1", 0), chains_by_book.get("2", 0), chains_by_book.get("3", 0),
              observed["span_rhetorical"], observed["span_semantic"],
              n_script + n_inline, n_wf))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
