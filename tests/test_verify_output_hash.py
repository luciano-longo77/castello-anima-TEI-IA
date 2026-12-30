"""Prove di tools/verify_output_hash.py: passa sul repository, fallisce su un codice alterato."""
import shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools/verify_output_hash.py"
VARIANTS = "variants/castello-anima-variants.xml"


def run(cwd):
    r = subprocess.run([sys.executable, str(TOOL)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


def copia(tmp_path):
    for d in ("tei", "variants", "logs"):
        shutil.copytree(ROOT / d, tmp_path / d)
    return tmp_path


def test_passa_sul_repository():
    code, out = run(ROOT)
    assert code == 0, out[-2000:]
    assert "15 codici ricalcolati" in out and "1 dichiarati non ricostruibili" in out


def test_rieseguito_vale_l_ultima_riga(tmp_path):
    repo = copia(tmp_path)
    p = repo / "logs/runs.tsv"
    righe = p.read_text(encoding="utf-8").splitlines(keepends=True)
    assert "f5009546450b" in righe[-1]
    p.write_text("".join(righe[:-1]), encoding="utf-8", newline="")      # resta la sola esecuzione storica
    code, out = run(repo)
    assert code == 1 and "fde0a870dfba in runs.tsv" in out, out[-2000:]


def test_fallisce_su_codice_alterato(tmp_path):
    repo = copia(tmp_path)
    for rel in (VARIANTS, "logs/runs.tsv"):          # stesso codice alterato nei due file: resta solo il ricalcolo
        p = repo / rel
        s = p.read_text(encoding="utf-8")
        assert "933432a8eb51" in s
        p.write_text(s.replace("933432a8eb51", "000000000000"), encoding="utf-8", newline="")
    code, out = run(repo)
    assert code == 1 and "non si ricalcola" in out, out[-2000:]


def test_fallisce_se_variants_e_runs_divergono(tmp_path):
    repo = copia(tmp_path)
    p = repo / VARIANTS
    s = p.read_text(encoding="utf-8")
    p.write_text(s.replace("output_hash=933432a8eb51", "output_hash=933432a8eb52", 1), encoding="utf-8", newline="")
    code, out = run(repo)
    assert code == 1 and "in runs.tsv" in out, out[-2000:]


def test_testo_esclude_note_editoriali():
    import importlib.util
    from lxml import etree
    spec = importlib.util.spec_from_file_location("voh", TOOL)
    voh = importlib.util.module_from_spec(spec); spec.loader.exec_module(voh)
    seg = etree.fromstring('<seg xmlns="http://www.tei-c.org/ns/1.0">a <cit>b</cit><note type="editorial">X</note>. c<!-- k --> d</seg>')
    assert voh.testo(seg) == "a b. c d"
    app = etree.fromstring('<seg xmlns="http://www.tei-c.org/ns/1.0">a<app><lem/><rdg><del>x</del></rdg></app> b</seg>')
    assert voh.testo(app) == "ax b" and voh.testo(app, rdg=False) == "a b"
