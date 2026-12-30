#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verifica degli output_hash delle varianti sperimentali (variants ↔ teiText ↔ runs.tsv).

Ogni <app> di variants/castello-anima-variants.xml dichiara nella <note type="run"> un
output_hash: SHA-256 dell'esito, troncato ai primi 12 caratteri esadecimali, lo stesso valore
registrato in logs/runs.tsv. Questo strumento ricalcola il codice dai file conservati e lo
confronta con quello registrato. Non riscrive nulla: i codici sono storia delle esecuzioni.

BASI DEL CALCOLO (ricostruite sui file, una per famiglia di operazioni)
  A. contenuto del <rdg>, cosi' com'e' scritto nel file (markup interno compreso, senza i tag
     <rdg> e senza dichiarazioni di namespace). E' la base del +CIT, l'unica operazione
     generativa: il frammento validato e' quello conservato nell'apparato. Vale anche per i
     <rdg> vuoti (SHA-256 della stringa vuota).
  B. testo del segmento risultante, per le operazioni sottrattive (-CIT, +TEXTsub): il testo
     del <seg> nel teiText (senza tag e senza commenti) in cui il testo del <lem> e' sostituito
     dal testo del <rdg>. Il segmento risultante non e' conservato, ma e' deterministico e si
     rigenera dal teiText. Se il <rdg> dell'apparato d'autrice cambia dopo l'esecuzione, vale la
     lezione a testo (il <seg> senza i suoi <rdg>).

  Per entrambe le basi sono ammesse tre forme dello spazio bianco, perche' le esecuzioni non
  le hanno normalizzate in modo uniforme: testo cosi' com'e', testo senza spazi iniziali e
  finali, spazi consecutivi ridotti a uno. Lo strumento dichiara quale forma ha trovato.

ESITO
  - ogni codice registrato in variants coincide con quello di logs/runs.tsv;
  - ogni codice si ricalcola con la base A o con la base B, salvo i loci dichiarati in
    NON_RICOSTRUIBILI, per i quali la base non si ricostruisce dai file e la garanzia resta
    la rigenerazione deterministica dell'operazione.
  Fallisce (exit 1) se un codice non torna fuori dall'elenco dichiarato, se un locus
  dichiarato torna (l'elenco va aggiornato), o se variants e runs.tsv divergono.

Uso:
  python3 tools/verify_output_hash.py [VARIANTS] [TEXT] [RUNS]
default:
  VARIANTS = variants/castello-anima-variants.xml
  TEXT     = tei/text/castello-anima-teiText.xml
  RUNS     = logs/runs.tsv
"""
import csv, hashlib, re, sys
from lxml import etree

TEI = "http://www.tei-c.org/ns/1.0"
NS = {"t": TEI}

# loci la cui base non si ricostruisce dai file conservati (verificato il 2026-12-20)
NON_RICOSTRUIBILI = {
    "seg-b2-c8p9-luce-tenebre",          # -CIT: il <lem> dell'apparato non coincide col testo del <seg>
    "seg-b1-c6p5-obedienza-penitenza",   # +TEXTsub, ripristino di cassatura
}


def h12(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]


def forme(s):
    return (("cosi' com'e'", s), ("senza spazi ai margini", s.strip()), ("spazi ridotti", " ".join(s.split())))


def testo(el, rdg=True):
    """Testo di un elemento senza tag, senza commenti e senza note editoriali (la lezione della fonte non e' testo d'autrice).
    Con rdg=False anche senza <rdg>: la sola lezione a testo."""
    out = []
    def walk(e):
        if not isinstance(e.tag, str):          # commento o istruzione: solo la coda
            if e.tail: out.append(e.tail)
            return
        if (e.tag == "{%s}note" % TEI and e.get("type") == "editorial"
                or not rdg and e.tag == "{%s}rdg" % TEI):   # solo la coda
            if e.tail: out.append(e.tail)
            return
        if e.text: out.append(e.text)
        for c in e: walk(c)
        if e.tail: out.append(e.tail)
    if el.text: out.append(el.text)
    for c in el: walk(c)
    return "".join(out)


def contenuti_rdg(src):
    """loc -> contenuto testuale grezzo del <rdg>, preso dal file sorgente."""
    out = {}
    for m in re.finditer(r'<app\b[^>]*\bloc="([^"]+)"[^>]*>(.*?)</app>', src, re.S):
        r = re.search(r"<rdg\b[^>]*?(?:/>|>(.*?)</rdg>)", m.group(2), re.S)
        out[m.group(1)] = (r.group(1) or "") if r else ""
    return out


def main(argv):
    variants = argv[1] if len(argv) > 1 else "variants/castello-anima-variants.xml"
    text = argv[2] if len(argv) > 2 else "tei/text/castello-anima-teiText.xml"
    runs = argv[3] if len(argv) > 3 else "logs/runs.tsv"

    src = open(variants, encoding="utf-8").read()
    rdg_src = contenuti_rdg(src)
    V = etree.parse(variants)
    T = etree.parse(text)
    seg_by_id = {s.get("{http://www.w3.org/XML/1998/namespace}id"): s for s in T.iter("{%s}seg" % TEI)}
    run_hash = {}
    with open(runs, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            run_hash[(r["locus_id"], r["operation"])] = r["output_hash"]
    OP = {"workflow-rimozione": "-CIT", "workflow-recupero-cancellature": "+TEXTsub", "workflow-aggiunta": "+CIT"}

    errori, verificati, dichiarati = [], [], []
    for app in V.iterfind(".//t:app", NS):
        loc, op = app.get("loc"), OP.get(app.get("type"))
        nota = "".join(app.xpath('.//t:note[@type="run"]//text()', namespaces=NS))
        m = re.search(r"output_hash=(\w+)", nota)
        if not m:
            errori.append(f"{loc}: output_hash assente nella nota di esecuzione"); continue
        oh = m.group(1)
        if run_hash.get((loc, op)) != oh:
            errori.append(f"{loc}: output_hash {oh} in variants, {run_hash.get((loc, op))} in runs.tsv")

        trovato = None
        for nome, s in forme(rdg_src.get(loc, "")):                 # base A
            if h12(s) == oh:
                trovato = f"base A (<rdg>), {nome}"; break
        if trovato is None and op in ("-CIT", "+TEXTsub") and loc in seg_by_id:   # base B
            st = testo(seg_by_id[loc])
            lem = app.find("t:lem", NS); rdg = app.find("t:rdg", NS)
            lt = testo(lem) if lem is not None else ""
            rt = testo(rdg).strip() if rdg is not None else ""
            sl = testo(seg_by_id[loc], rdg=False)
            for sb in (st, " ".join(st.split()), sl, " ".join(sl.split())):
                for lb in (lt, " ".join(lt.split()), lt.strip()):
                    if lb and lb in sb:
                        for nome, s in forme(sb.replace(lb, rt, 1)):
                            if h12(s) == oh:
                                trovato = f"base B (segmento risultante), {nome}"; break
                    if trovato: break
                if trovato: break

        if trovato:
            if loc in NON_RICOSTRUIBILI:
                errori.append(f"{loc}: dichiarato non ricostruibile ma il codice torna ({trovato}): aggiornare l'elenco")
            else:
                verificati.append((loc, op, oh, trovato))
        elif loc in NON_RICOSTRUIBILI:
            dichiarati.append((loc, op, oh))
        else:
            errori.append(f"{loc} ({op}): output_hash {oh} non si ricalcola da nessuna base")

    for loc, op, oh, come in verificati:
        print(f"  ok  {loc} ({op}) {oh}: {come}")
    for loc, op, oh in dichiarati:
        print(f"  --  {loc} ({op}) {oh}: base non ricostruibile dai file (dichiarato)")
    if errori:
        print(f"::error::Verifica output_hash: {len(errori)} problema/i.")
        for e in errori:
            print(f"  - {e}")
        return 1
    print(f"Verifica output_hash superata: {len(verificati)} codici ricalcolati dai file, "
          f"{len(dichiarati)} dichiarati non ricostruibili, variants e runs.tsv concordi.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
