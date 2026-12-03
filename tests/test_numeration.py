"""Tests unitaires du module de numération, écrits avant le code (TDD)."""

import pytest

from numeration import epeler


@pytest.mark.parametrize(
    ("nombre", "attendu"),
    [
        (0, "zéro"),
        (1, "un"),
        (2, "deux"),
        (3, "trois"),
        (4, "quatre"),
        (5, "cinq"),
        (6, "six"),
        (7, "sept"),
        (8, "huit"),
        (9, "neuf"),
        (10, "dix"),
        (11, "onze"),
        (12, "douze"),
        (13, "treize"),
        (14, "quatorze"),
        (15, "quinze"),
        (16, "seize"),
    ],
)
def test_epeler_de_0_a_16(nombre, attendu):
    assert epeler(nombre) == attendu


@pytest.mark.parametrize(
    ("nombre", "attendu"),
    [(17, "dix-sept"), (18, "dix-huit"), (19, "dix-neuf")],
)
def test_epeler_de_17_a_19(nombre, attendu):
    assert epeler(nombre) == attendu


@pytest.mark.parametrize(
    ("nombre", "attendu"),
    [(20, "vingt"), (22, "vingt-deux"), (25, "vingt-cinq"), (29, "vingt-neuf")],
)
def test_epeler_les_vingtaines(nombre, attendu):
    assert epeler(nombre) == attendu


@pytest.mark.parametrize(
    ("nombre", "attendu"),
    [
        (30, "trente"),
        (34, "trente-quatre"),
        (40, "quarante"),
        (47, "quarante-sept"),
        (50, "cinquante"),
        (52, "cinquante-deux"),
        (60, "soixante"),
        (66, "soixante-six"),
        (70, "septante"),
        (77, "septante-sept"),
        (80, "huitante"),
        (88, "huitante-huit"),
        (90, "nonante"),
        (99, "nonante-neuf"),
    ],
)
def test_epeler_les_autres_dizaines_en_suisse(nombre, attendu):
    assert epeler(nombre) == attendu
