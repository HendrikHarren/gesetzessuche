"""Tests for article-style norms (e.g. EGBGB) where 'Art N' lives in gliederungsbez."""

import tempfile
from pathlib import Path

from gesetzessuche.parser import parse_gesetz
from gesetzessuche.search import LawSearch

XML = """<?xml version="1.0" encoding="UTF-8"?>
<dokumente builddate="20260101000000" doknr="TEST">
<norm builddate="20260101000000" doknr="T0"><metadaten><jurabk>TESTEG</jurabk><langue>Testgesetz</langue></metadaten></norm>
<norm builddate="20260101000000" doknr="T1"><metadaten><jurabk>TESTEG</jurabk>
<gliederungseinheit><gliederungskennzahl>1</gliederungskennzahl><gliederungsbez>Art 3</gliederungsbez><gliederungstitel>Anwendungsbereich</gliederungstitel></gliederungseinheit></metadaten>
<textdaten><text format="XML"><Content><P>Artikel drei Text.</P></Content></text></textdaten></norm>
<norm builddate="20260101000000" doknr="T2"><metadaten><jurabk>TESTEG</jurabk><enbez>§ 3</enbez><titel>Paragraph drei</titel></metadaten>
<textdaten><text format="XML"><Content><P>Paragraph drei Text.</P></Content></text></textdaten></norm>
<norm builddate="20260101000000" doknr="T3"><metadaten><jurabk>TESTEG</jurabk><enbez>Art 1</enbez></metadaten>
<textdaten><text format="XML"><Content><P>Artikel eins Text.</P></Content></text></textdaten></norm>
</dokumente>
"""


def _search() -> LawSearch:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "t.xml"
        path.write_text(XML, encoding="utf-8")
        return LawSearch(parse_gesetz(path), "TESTEG")


def test_article_from_gliederungsbez() -> None:
    result = _search().get_by_reference("TESTEG Art. 3")
    assert result is not None and "Artikel drei Text." in result


def test_paragraph_not_confused_with_article() -> None:
    result = _search().get_by_reference("TESTEG § 3")
    assert result is not None and "Paragraph drei Text." in result


def test_regular_enbez_article() -> None:
    result = _search().get_by_reference("TESTEG Artikel 1")
    assert result is not None and "Artikel eins Text." in result
