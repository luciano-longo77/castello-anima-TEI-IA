"""Test di tools/impact_index.py: conteggio OK/divergenti/saltati, parsing di <fs> e della tabella --bands."""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "impact_index.py"


def fs(fid, seg, n, a):
    idattr = f' xml:id="{fid}"' if fid else ""
    return (f'<fs{idattr} corresp="#{seg}"><f name="N"><numeric value="{n}"/></f>'
            f'<f name="A"><numeric value="{a}"/></f></fs>')


def tei(segs, fss):
    return ('<TEI xmlns="http://www.tei-c.org/ns/1.0"><text><body><p>' + "".join(segs)
            + '</p></body></text><standOff>' + "".join(fss) + '</standOff></TEI>')


# declaratio F=3, N critica .90, A alta .85 -> I=(4+1.8+.85)/7=0.95 -> impact-critical
OK_SEG = '<seg xml:id="s1" ana="#operation-declaratio #impact-critical">a</seg>'
OK_FS = fs("fs1", "s1", 0.90, 0.85)


def run(tmp_path, xml, *extra):
    f = tmp_path / "t.xml"
    f.write_text(xml, encoding="utf-8")
    r = subprocess.run([sys.executable, str(TOOL), str(f), *extra], capture_output=True,
                       text=True, encoding="utf-8", cwd=tmp_path)
    return r.returncode, r.stdout


def test_corpus_reale_passa():
    r = subprocess.run([sys.executable, str(TOOL), "tei/text/castello-anima-teiText.xml"],
                       capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    assert r.returncode == 0, r.stdout[-2000:]
    assert "944 OK, 0 divergenti" in r.stdout and "0 saltati" in r.stdout


def test_segmento_discontinuo_conta_una_volta(tmp_path):
    parti = [OK_SEG.replace('xml:id="s1"', 'xml:id="s1" part="I" next="#s1-F"'), '<seg xml:id="s1-F" part="F" prev="#s1">b</seg>']
    code, out = run(tmp_path, tei(parti, [OK_FS]))
    assert code == 0 and "segmenti: 1 " in out and "1 OK, 0 divergenti" in out and "0 saltati" in out


def test_ok(tmp_path):
    code, out = run(tmp_path, tei([OK_SEG], [OK_FS]))
    assert code == 0 and "1 OK, 0 divergenti" in out and "0 saltati" in out


def test_saltati_non_contati_come_ok(tmp_path):
    # s2 senza operation (F non derivabile), s3 senza <fs>: prima contavano come OK
    segs = [OK_SEG, '<seg xml:id="s2">b</seg>', '<seg xml:id="s3" ana="#operation-declaratio">c</seg>']
    code, out = run(tmp_path, tei(segs, [OK_FS]))
    assert "1 OK, 0 divergenti" in out and "2 saltati" in out
    assert code == 0


def test_divergenza_exit_1(tmp_path):
    seg = OK_SEG.replace("impact-critical", "impact-low")
    code, out = run(tmp_path, tei([seg], [OK_FS]))
    assert code == 1 and "0 OK, 1 divergenti" in out


def test_xml_malformato_exit_2(tmp_path):
    code, out = run(tmp_path, tei([OK_SEG], [OK_FS])[:-5])
    assert code == 2 and "ben formato" in out


def test_fs_senza_id_non_si_sovrascrivono(tmp_path):
    seg2 = '<seg xml:id="s2" ana="#operation-declaratio #impact-critical">b</seg>'
    code, out = run(tmp_path, tei([OK_SEG, seg2], [fs(None, "s1", .9, .85), fs(None, "s2", .9, .85)]))
    assert "<fs>: 2" in out and "2 OK" in out and code == 0


def test_numeric_non_numerico_segnalato(tmp_path):
    for bad in ("abc", "nan"):
        code, out = run(tmp_path, tei([OK_SEG], [fs("fs1", "s1", bad, 0.85)]))
        assert code == 1 and "non numerico" in out and "1 saltati" in out


def test_fs_doppia_segnalata(tmp_path):
    code, out = run(tmp_path, tei([OK_SEG], [OK_FS, fs("fs2", "s1", .9, .85)]))
    assert code == 1 and "referenziato da 2 <fs>" in out


def test_bands_csv(tmp_path):
    b = tmp_path / "b.csv"
    b.write_text("\ufeff# commento\n  # commento indentato\n\ns1;Critica;alta\n", encoding="utf-8")
    code, out = run(tmp_path, tei([OK_SEG], [OK_FS]), "--bands", str(b))
    assert code == 0 and "1 OK, 0 divergenti" in out


def test_bands_csv_errori(tmp_path):
    b = tmp_path / "b.csv"
    b.write_text("s1;altissima;alta\nsX;alta;alta\ns1;alta\n", encoding="utf-8")
    code, out = run(tmp_path, tei([OK_SEG], []), "--bands", str(b))
    assert code == 1
    assert "fuori vocabolario" in out and "non e' un <seg>" in out and "2 campi" in out
