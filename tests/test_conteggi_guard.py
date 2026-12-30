"""Prove di tools/conteggi_guard.py: un segmento discontinuo vale una sola unita'."""
import importlib.util
from pathlib import Path
from lxml import etree

spec = importlib.util.spec_from_file_location("cg", Path(__file__).resolve().parents[1] / "tools/conteggi_guard.py")
cg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)


def unita(nxt="#a-F", prev="#a"):
    return cg.count_units(etree.fromstring(
        f'<p xmlns="http://www.tei-c.org/ns/1.0"><seg xml:id="a" part="I" next="{nxt}">x</seg>'
        f'<seg xml:id="g">y</seg><seg xml:id="a-F" part="F" prev="{prev}">z</seg></p>'))


def test_segmento_discontinuo_conta_una_volta():
    assert unita() == 2


def test_parte_f_sganciata_resta_contata():
    assert unita(prev="#g") == 3 and unita(nxt="#g") == 3


def test_conta_i_valori_di_un_asse():
    r = etree.fromstring('<p xmlns="http://www.tei-c.org/ns/1.0"><seg ana="#impact-low #operation-declaratio"/>'
                         '<seg ana="#impact-low"/><span ana="#impact-high"/><seg/></p>')
    assert cg.count_ana(r, "impact") == {"low": 2} and cg.count_ana(r, "operation") == {"declaratio": 1}


def test_guardie_tardive_esclude_certezza_bassa():
    r = etree.fromstring('<p xmlns="http://www.tei-c.org/ns/1.0">'
                         '<seg xml:id="seg-b3-a" ana="#impact-critical"><add hand="#ink_3-dark"/><add hand="#ink_3-dark"/></seg>'
                         '<seg xml:id="seg-b3-b" ana="#impact-low"><add hand="#ink_3-dark" cert="medium"/></seg>'
                         '<seg xml:id="seg-b3-c" ana="#impact-high"><add hand="#ink_3-dark" cert="low"/></seg>'
                         '<seg xml:id="seg-b2-d" ana="#impact-high"><add hand="#ink_2"/></seg></p>')
    assert cg.count_late(r) == {"3": (2, 1)}


def test_medie_di_I_nella_didascalia():
    fs = '<fs corresp="#seg-b{}-x"><f name="I"><numeric value="{}"/></f></fs>'
    r = etree.fromstring('<p xmlns="http://www.tei-c.org/ns/1.0">' + fs.format(1, "0.333") + fs.format(1, "0.405")
                         + fs.format(2, "0.907") + '</p>')
    assert cg.mean_I(r) == {"I": "0,37", "II": "0,91"}
    assert cg.caption_means("per Libro (I medio: I 0,37 · II 0,91) e") == cg.mean_I(r)
    assert cg.caption_means("senza didascalia") == {}


def test_didascalia_rimasta_indietro_fa_fallire(tmp_path, monkeypatch, capsys):
    root = Path(__file__).resolve().parents[1]
    html = (root / cg.FIG2).read_text(encoding="utf-8")
    vecchia = tmp_path / "fig2.html"
    vecchia.write_text(html.replace("II 0,47", "II 0,46"), encoding="utf-8")
    monkeypatch.chdir(root)
    assert cg.main(["x"]) == 0
    monkeypatch.setattr(cg, "FIG2", str(vecchia))
    assert cg.main(["x"]) == 1 and "medie di I per libro" in capsys.readouterr().out
