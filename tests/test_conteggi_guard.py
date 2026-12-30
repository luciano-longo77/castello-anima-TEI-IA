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
