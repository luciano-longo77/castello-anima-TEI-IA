"""Fixture negative delle guardie: ogni guardia passa sul repository e FALLISCE su una copia mutata.

Ogni test copia i dati reali in una cartella temporanea, applica una mutazione minima e lancia
la guardia con i percorsi di default (relativi alla cartella di lavoro). Il repository non si tocca.
"""
import hashlib, os, re, shutil, subprocess, sys, textwrap
from pathlib import Path
import pytest
from lxml import etree, isoschematron

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ".github/workflows/scripts"
TEXT = "tei/text/castello-anima-teiText.xml"
HEADER = "tei/header/castello-anima-teiHeader.xml"
GUIDA = "docs/teiText-guida-codifica.md"
RUBRICHE = "docs/rubriche-D1-D3.md"
TSV = "logs/D1-D3.tsv"
VARIANTS = "variants/castello-anima-variants.xml"
HGUIDA = "tei/header/teiHeader-GUIDA.md"
ODD = "tei/text/schema/teiText-odd.odd"

GUARDS = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / SCRIPTS).glob("*_guard.py")) + [
    "tools/conteggi_guard.py", "tools/revisionDesc_guard.py"]


def run(guard, cwd):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}   # console Windows: cp1252 non stampa ≠ → …
    r = subprocess.run([sys.executable, str(ROOT / guard)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=env)
    return r.returncode, r.stdout + r.stderr


@pytest.fixture
def repo(tmp_path):
    for d in ("tei", "docs", "logs", "variants", "vocab", "schema", SCRIPTS):
        shutil.copytree(ROOT / d, tmp_path / d)
    return tmp_path


def mutate(repo, rel, old, new, regex=False, in_comments=False):
    """Sostituisce la prima occorrenza; negli XML, salvo in_comments, solo FUORI dai commenti."""
    p = repo / rel
    s = p.read_text(encoding="utf-8")
    hay = s
    if rel.endswith(".xml") and not in_comments:   # maschera i commenti a parita' di lunghezza
        hay = re.sub(r"<!--.*?-->", lambda m: "\0" * len(m.group(0)), s, flags=re.S)
    m = re.search(old if regex else re.escape(old), hay)
    assert m, f"frammento non trovato in {rel}: {old[:60]!r}"
    s2 = s[:m.start()] + m.expand(new if regex else new.replace("\\", "\\\\")) + s[m.end():]
    assert s2 != s, f"mutazione senza effetto su {rel}"
    p.write_text(s2, encoding="utf-8", newline="")


@pytest.mark.parametrize("guard", GUARDS)
def test_guardia_passa_sul_repository(guard):
    code, out = run(guard, ROOT)
    assert code == 0, out[-2000:]


# guardia -> (file, vecchio, nuovo[, regex]) : una violazione minima per ciascuna
NEGATIVE = {
    f"{SCRIPTS}/attr_values_guard.py": (TEXT, '<del rend="strikethrough"', '<del rend="sbarrato"'),
    f"{SCRIPTS}/cit_glossa_guard.py": (TEXT, '<note type="glossa" ana="#operation-precisatio"/>',
                                       '<note type="glossa" ana="#operation-precisatio #impact-low"/>'),
    f"{SCRIPTS}/citazioni_guard.py": (TEXT, "<bibl>Ps 135,4</bibl>", "<bibl></bibl>"),
    f"{SCRIPTS}/commenti_guard.py": (TEXT, "N=bassa/0.30", "N=bassa/None", False, True),
    f"{SCRIPTS}/cooccurrence_guard.py": (TEXT, 'ana="#pedagogia-introduzione #operation-delimitazione',
                                         'ana="#pedagogia-introduzione #operation-delimitazione #operation-precisatio'),
    f"{SCRIPTS}/e2_guard.py": (TEXT, 'ana="#pedagogia-introduzione #operation-delimitazione',
                               'ana="#pedagogia-introduzione #operation-inesistente'),
    f"{SCRIPTS}/fig_area_guard.py": (TEXT, '<span from="#rs-castello-anima" ana="#fig-metafora">',
                                     '<span from="#rs-castello-anima" ana="#area-metafora">'),
    f"{SCRIPTS}/interventi_guard.py": (TEXT, '<supplied reason="hole" resp="#editor" cert="high">',
                                       '<supplied reason="hole" resp="#editor">'),
    f"{SCRIPTS}/note_type_guard.py": (TEXT, '<note type="material" resp="#editor">',
                                      '<note type="materiale" resp="#editor">'),
    f"{SCRIPTS}/odd_consistency_guard.py": (GUIDA, "`expunged` · `crossed` |", "`expunged` |"),
    f"{SCRIPTS}/odd_rng_sync_guard.py": (ODD, '<moduleRef key="corpus"/>', '<moduleRef key="corpus"></moduleRef>'),
    f"{SCRIPTS}/regole_fissate_guard.py": (TEXT, '<retrace hand="#ink_1" cert="medium">',
                                           '<retrace hand="#ink_3-dark" cert="medium">'),
    f"{SCRIPTS}/rubriche_bands_guard.py": (TSV, "media\tmedia\t+0.00", "media\tmedia\t+0.25"),
    f"{SCRIPTS}/skos_guard.py": ("vocab/castello-anima-vocab.ttl", 'skos:notation "#operation-delimitazione"',
                                 'skos:notation "#operation-delimitazioneX"'),
    f"{SCRIPTS}/variants_crossref_guard.py": (VARIANTS, 'loc="seg-b2-c8p9-luce-tenebre"', 'loc="seg-inesistente"'),
    f"{SCRIPTS}/whitespace_guard.py": (TEXT, r"([^\W\d_])(<subst\b[^>]*>)(<del)", r"\1\2\n   \3", True),  # subst saldato a parola
    "tools/conteggi_guard.py": (TEXT, "<cit>", "<cit><quote>x</quote><bibl>x</bibl></cit><cit>"),
    "tools/revisionDesc_guard.py": (HEADER, '<change when="2026-12-07"', '<change when="2025-12-07"'),
}


def test_ogni_guardia_ha_una_fixture_negativa():
    assert set(NEGATIVE) == set(GUARDS)


@pytest.mark.parametrize("guard", GUARDS)
def test_guardia_fallisce_sulla_mutazione(guard, repo):
    mutate(repo, *NEGATIVE[guard])
    code, out = run(guard, repo)
    assert code == 1, out[-2000:]


# ---------------------------------------------------------------- casi specifici
def fails_with(guard, repo, *needles):
    code, out = run(guard, repo)
    assert code == 1, out[-2000:]
    for n in needles:
        assert n in out, f"{n!r} assente da:\n{out[-2000:]}"


RUB = f"{SCRIPTS}/rubriche_bands_guard.py"
D1_NULLA = "| **nulla** | 0.15 |"


def test_rubriche_tre_bande(repo):
    s = (repo / RUBRICHE).read_text(encoding="utf-8")
    line = next(l for l in s.splitlines(True) if l.startswith(D1_NULLA))
    mutate(repo, RUBRICHE, line, "")
    mutate(repo, HEADER, '"clarity_band": ["alta","media","bassa","nulla"]', '"clarity_band": ["alta","media","bassa"]')
    tsv = repo / TSV   # nel TSV la banda tolta diventa 'bassa', per isolare il controllo sul numero di bande
    tsv.write_text(tsv.read_text(encoding="utf-8").replace("\tnulla\t", "\tbassa\t"), encoding="utf-8", newline="")
    fails_with(RUB, repo, "3 bande", "attese 4")


def test_rubriche_cinque_bande(repo):
    mutate(repo, RUBRICHE, D1_NULLA, "| **minima** | -0.10 | x |\n" + D1_NULLA)
    fails_with(RUB, repo, "5 bande")


def test_rubriche_banda_ripetuta_in_tabella(repo):
    mutate(repo, RUBRICHE, D1_NULLA, "| **alta** | 0.90 | doppione |\n" + D1_NULLA)
    fails_with(RUB, repo, "banda 'alta' ripetuta")


def test_rubriche_nome_ripetuto_nel_header(repo):
    mutate(repo, HEADER, '"clarity_band": ["alta","media","bassa","nulla"]',
           '"clarity_band": ["alta","media","bassa","nulla","alta"]')
    fails_with(RUB, repo, "nomi ripetuti", "'alta'")


def test_rubriche_riga_tabella_illeggibile(repo):
    mutate(repo, RUBRICHE, D1_NULLA, "| **nulla** | zero virgola quindici |")
    fails_with(RUB, repo, "non leggibile")


def test_rubriche_riga_corta_nel_tsv(repo):
    lines = (repo / TSV).read_text(encoding="utf-8").splitlines(True)
    mutate(repo, TSV, lines[1], "\t".join(lines[1].split("\t")[:6]) + "\n")
    fails_with(RUB, repo, "riga con 6 colonne")


def test_rubriche_colonna_ripetuta_nel_tsv(repo):
    s = (repo / TSV).read_text(encoding="utf-8").splitlines()
    (repo / TSV).write_text("".join(f"{l}\t{'dD1' if i == 0 else '+9.00'}\n" for i, l in enumerate(s)),
                            encoding="utf-8", newline="")
    fails_with(RUB, repo, "colonne ripetute", "'dD1'")


def test_rubriche_tsv_solo_intestazione(repo):
    lines = (repo / TSV).read_text(encoding="utf-8").splitlines(True)
    (repo / TSV).write_text(lines[0], encoding="utf-8", newline="")
    fails_with(RUB, repo, "nessuna riga di dati")


@pytest.mark.parametrize("bad", ["nan", "NaN", "inf"])
def test_rubriche_scarto_nan(repo, bad):
    mutate(repo, TSV, "media\tmedia\t+0.00", f"media\tmedia\t{bad}")
    fails_with(RUB, repo, "non numerico")


def test_rubriche_ancore_fuori_intervallo(repo):
    # spostate di +0,25: griglia e scarti restano corretti, solo l'intervallo [0,1] e' violato
    for band, old, new in (("alta", "0.90", "1.15"), ("media", "0.65", "0.90"),
                           ("bassa", "0.40", "0.65"), ("nulla", "0.15", "0.40")):
        mutate(repo, RUBRICHE, f"| **{band}** | {old} |", f"| **{band}** | {new} |")
    fails_with(RUB, repo, "fuori da [0,1]")


VAR = f"{SCRIPTS}/variants_crossref_guard.py"


def test_variants_model_disallineato(repo):
    mutate(repo, VARIANTS, "model=n/a", "model=claude-opus-4-8")
    fails_with(VAR, repo, "model runs.tsv='n/a'")


def test_variants_esito_disallineato(repo):
    mutate(repo, VARIANTS, "esito=approvata", "esito=respinta")
    fails_with(VAR, repo, "esito runs.tsv=")


RD = "tools/revisionDesc_guard.py"


def test_revisiondesc_ordine(repo):
    mutate(repo, HEADER, '<change when="2026-12-07"', '<change when="2025-12-07"')
    fails_with(RD, repo, "[2]")


def test_revisiondesc_data_non_iso(repo):
    mutate(repo, HEADER, '<change when="2026-12-07"', '<change when="07/12/2026"')
    fails_with(RD, repo, "[1]")


def test_revisiondesc_who(repo):
    mutate(repo, HEADER, '<change when="2026-12-07" who="#editor"', '<change when="2026-12-07" who="#nessuno"')
    fails_with(RD, repo, "[3]", "#nessuno")


def test_revisiondesc_ana(repo):
    mutate(repo, HEADER, 'who="#editor" ana="#fase-quality-assurance"', 'who="#editor" ana="#impact-low"')
    fails_with(RD, repo, "[4]", "#impact-low")


E2 = f"{SCRIPTS}/e2_guard.py"


def test_e2_id_non_categoria_su_seg(repo):
    mutate(repo, TEXT, 'ana="#pedagogia-introduzione #operation-delimitazione',
           'ana="#seg-b1-c1p1-miseria-creato #operation-delimitazione')
    fails_with(E2, repo, "non e' una categoria della tassonomia")


def test_e2_interp_locale_su_seg(repo):
    mutate(repo, TEXT, 'ana="#pedagogia-introduzione #operation-delimitazione',
           'ana="#fig-metafora #operation-delimitazione')
    fails_with(E2, repo, "non e' una categoria della tassonomia")


INT = f"{SCRIPTS}/interventi_guard.py"


def test_interventi_lem_non_txt_c(repo):
    mutate(repo, TEXT, '<lem wit="#txt-c"', '<lem wit="#txt-b0"')
    fails_with(INT, repo, "atteso '#txt-c'")


def test_variants_lem_non_txt_c(repo):
    mutate(repo, VARIANTS, '<lem wit="#txt-c"', '<lem wit="#txt-b0"')
    fails_with(VAR, repo, "atteso '#txt-c'")


CONT = "tools/conteggi_guard.py"


def test_conteggi_guardia_in_piu(repo):
    shutil.copy(ROOT / ".github/workflows/main.yml", repo / ".github/workflows/main.yml")
    for y in (ROOT / ".github/workflows").glob("*.yml"):
        shutil.copy(y, repo / ".github/workflows" / y.name)
    (repo / SCRIPTS / "nuova_guard.py").write_text("", encoding="utf-8")
    fails_with(CONT, repo, "guardie script: atteso 16, osservato 17", "guardie totale: atteso 19, osservato 20")


def test_revisiondesc_conteggio(repo):
    mutate(repo, HGUIDA, r"\*\*\d+ `<change>`\*\*", "**0 `<change>`**", regex=True)
    fails_with(RD, repo, "[5]")


def test_xml_model_inesistente(repo):
    mutate(repo, VARIANTS, 'href="../schema/tei_all.rng"', 'href="../schema/assente.rng"')
    fails_with(RD, repo, "[6]", "assente.rng")


ODD_RNG = f"{SCRIPTS}/odd_rng_sync_guard.py"


def test_odd_rng_sync_impronta(repo):
    # l'ODD cambia (byte diversi) ma l'impronta no -> la guardia deve fermare e chiedere di rigenerare
    mutate(repo, ODD, '<moduleRef key="corpus"/>', '<moduleRef key="corpus"></moduleRef>')
    fails_with(ODD_RNG, repo, "l'ODD e' cambiato", "rigenera")


def test_odd_rng_sync_valore_assente_in_rng(repo):
    # una valList chiusa dell'ODD senza riscontro nella RNG derivata -> drift strutturale
    mutate(repo, "tei/text/schema/castello-anima-teiText.rng", "<value>glossa</value>", "")
    fails_with(ODD_RNG, repo, "valList chiuse", "glossa")


def test_odd_rng_sync_rng_modificata_a_mano(repo):
    mutate(repo, "tei/text/schema/castello-anima-teiText.rng", "Schema generated", "Schema  generated")
    fails_with(ODD_RNG, repo, "la RNG e' cambiata")


def test_odd_rng_sync_valore_su_altro_attributo(repo):
    # "sub" manca in head/@type ma resta in hi/@rend: con impronta aggiornata deve fermarsi il controllo [3]
    rel = "tei/text/schema/castello-anima-teiText.rng"
    old = hashlib.sha256((repo / rel).read_bytes()).hexdigest()
    mutate(repo, rel, r'(<element name="head">(?:(?!</element>)[\s\S])*?)<value>sub</value>', r"\1<value>main</value>", True)
    mutate(repo, "tei/text/schema/teiText-odd.sha256", old, hashlib.sha256((repo / rel).read_bytes()).hexdigest())
    fails_with(ODD_RNG, repo, "head/@type", "sub")


@pytest.mark.parametrize("nome, messaggio", [("taxonomy-odd.odd", "l'ODD e' cambiato"),
                                             ("taxonomy-rng.rng", "la RNG e' cambiata"),
                                             ("taxonomy-sch.sch", "lo Schematron e' cambiato")])
def test_odd_rng_sync_impronte_tassonomia(repo, nome, messaggio):
    p = repo / "tei/taxonomy/schema" / nome
    p.write_bytes(p.read_bytes() + b"\n")
    fails_with(ODD_RNG, repo, messaggio, nome)


# ------------------------------------------------ validazione della tassonomia (script dentro main.yml)
def valida_tassonomia(cwd):
    y = (ROOT / ".github/workflows/main.yml").read_text(encoding="utf-8")
    code = textwrap.dedent(re.search(r"validate_taxonomy\.py << 'PYEOF'\n(.*?)\n +PYEOF\n", y, re.S).group(1))
    script = cwd / "validate_taxonomy.py"
    script.write_text(code, encoding="utf-8")
    return run(script, cwd)


def test_tassonomia_valida(repo):
    code, out = valida_tassonomia(repo)
    assert code == 0, out[-2000:]


@pytest.mark.parametrize("old, new", [('xml:id="impact-low"', 'xml:id="impact-high"'),          # fra category
                                      ("<catDesc>", '<catDesc xml:id="impact-high">')])        # su un altro elemento
def test_tassonomia_xmlid_duplicato(repo, old, new):
    mutate(repo, "tei/taxonomy/tassonomia-gh.xml", old, new)
    code, out = valida_tassonomia(repo)
    assert code == 1 and "xml:id duplicati: impact-high" in out, out[-2000:]


# ------------------------------------------------ @type degli strati standOff e Schematron dell'indice
@pytest.mark.parametrize("el, old", [("standOff", "impact-index"), ("spanGrp", "figura"),
                                     ("interpGrp", "figura-retorica"), ("linkGrp", "tema"), ("link", "tema")])
def test_type_strati_standoff_fuori_vocabolario(repo, el, old):
    mutate(repo, TEXT, rf'(<{el} [^>]*?\btype="){old}"', r'\1inventato"', True)
    fails_with(f"{SCRIPTS}/attr_values_guard.py", repo, f'<{el} @type="inventato"> non ammesso')


@pytest.fixture(scope="module")
def indice():
    """Primo <seg> con la sua <fs>, dal teiText reale: sull'intero testo lo Schematron e' lento."""
    ns = {"t": "http://www.tei-c.org/ns/1.0"}
    root = etree.parse(str(ROOT / TEXT)).getroot()
    seg = root.find(".//t:text//t:seg[@ana]", ns)
    sid = seg.get("{http://www.w3.org/XML/1998/namespace}id")
    fs = root.find(f".//t:fs[@corresp='#{sid}']", ns)
    seg_s, fs_s = (etree.tostring(e, encoding="unicode", with_tail=False) for e in (seg, fs))
    sch = isoschematron.Schematron(etree.parse(str(ROOT / "schema/impactindex.sch")), store_report=True)

    def check(change):
        doc = etree.fromstring(f'<TEI xmlns="{ns["t"]}"><standOff>{change(fs_s)}</standOff>'
                               f'<text><body><p>{seg_s}</p></body></text></TEI>').getroottree()
        sch.validate(doc)
        return ["".join(a.itertext()) for a in
                sch.validation_report.iter("{http://purl.oclc.org/dsdl/svrl}failed-assert")]
    return check


def test_schematron_fs_reale_valida(indice):
    assert indice(lambda fs: fs) == []


@pytest.mark.parametrize("change, atteso", [
    (lambda fs: fs.replace("</fs>", '<f name="inventato"><numeric value="9"/></f></fs>'), "C2: fs d'impatto con campi"),
    (lambda fs: re.sub(r'(<f name="F">.*?</f>)', r"\1\1", fs), "C2: fs d'impatto con campi"),
    (lambda fs: re.sub(r'(<f name="Fnorm"><numeric value=")[^"]*', r"\g<1>0.9", fs), "R2: Fnorm=0.9"),
    (lambda fs: re.sub(r'(<f name="F"><numeric value=")[^"]*', r"\g<1>4", fs), "R2: F=4 fuori vocabolario"),
    (lambda fs: fs + '<fs xml:id="orfana"><f name="N"><numeric value="0.30"/></f></fs>', "C0:"),
], ids=["campo-inventato", "campo-ripetuto", "Fnorm", "F-fuori-vocabolario", "fs-orfana"])
def test_schematron_indice_negativi(indice, change, atteso):
    assert any(atteso in m for m in indice(change))
