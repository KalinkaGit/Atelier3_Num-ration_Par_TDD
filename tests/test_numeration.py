"""Tests unitaires du module de numération, écrits avant le code (TDD)."""

import pytest

from numeration import BELGIQUE, FRANCE, SUISSE, Variante, epeler

# Étape 1 - Dizaines (formulation suisse : septante, huitante, nonante)
DIZAINES = [
    # mots simples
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
    # dix-sept à dix-neuf
    (17, "dix-sept"),
    (18, "dix-huit"),
    (19, "dix-neuf"),
    # dizaines piles et composées
    (20, "vingt"),
    (22, "vingt-deux"),
    (25, "vingt-cinq"),
    (29, "vingt-neuf"),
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
    # liaison "-et-un"
    (21, "vingt-et-un"),
    (31, "trente-et-un"),
    (41, "quarante-et-un"),
    (51, "cinquante-et-un"),
    (61, "soixante-et-un"),
    (71, "septante-et-un"),
    (81, "huitante-et-un"),
    (91, "nonante-et-un"),
]


@pytest.mark.parametrize(("nombre", "attendu"), DIZAINES)
def test_epeler_les_dizaines(nombre, attendu):
    assert epeler(nombre) == attendu


# Étape 2 - Centaines
CENTAINES = [
    (100, "cent"),
    (101, "cent un"),
    (110, "cent dix"),
    (117, "cent dix-sept"),
    (121, "cent vingt-et-un"),
    (180, "cent huitante"),
    (199, "cent nonante-neuf"),
    # autres centaines, non piles : "cent" invariable
    (201, "deux cent un"),
    (321, "trois cent vingt-et-un"),
    (517, "cinq cent dix-sept"),
    (870, "huit cent septante"),
    (999, "neuf cent nonante-neuf"),
    # centaines piles : "cents" au pluriel
    (200, "deux cents"),
    (300, "trois cents"),
    (900, "neuf cents"),
]


@pytest.mark.parametrize(("nombre", "attendu"), CENTAINES)
def test_epeler_les_centaines(nombre, attendu):
    assert epeler(nombre) == attendu


# Étape 3 - Milliers
MILLIERS = [
    (1000, "mille"),
    (1001, "mille un"),
    (1021, "mille vingt-et-un"),
    (1100, "mille cent"),
    (1200, "mille deux cents"),
    (1999, "mille neuf cent nonante-neuf"),
    # 2000 à 9999 : "mille" est invariable
    (2000, "deux mille"),
    (3001, "trois mille un"),
    (5300, "cinq mille trois cents"),
    (7071, "sept mille septante-et-un"),
    (9999, "neuf mille neuf cent nonante-neuf"),
    # dizaines et centaines de milliers
    (10_000, "dix mille"),
    (17_000, "dix-sept mille"),
    (21_000, "vingt-et-un mille"),
    (99_999, "nonante-neuf mille neuf cent nonante-neuf"),
    (100_000, "cent mille"),
    (101_000, "cent un mille"),
    # "cent" reste invariable devant "mille"
    (200_000, "deux cent mille"),
    (300_100, "trois cent mille cent"),
    (400_200, "quatre cent mille deux cents"),
    (999_999, "neuf cent nonante-neuf mille neuf cent nonante-neuf"),
]


@pytest.mark.parametrize(("nombre", "attendu"), MILLIERS)
def test_epeler_les_milliers(nombre, attendu):
    assert epeler(nombre) == attendu


@pytest.mark.parametrize("nombre", [-1, 1_000_000])
def test_epeler_hors_bornes_leve_une_erreur(nombre):
    with pytest.raises(ValueError, match="0 et 999 999"):
        epeler(nombre)


# Étape 4 - Options multi-francophones
SOIXANTE_DIX = [
    (70, "soixante-dix"),
    (71, "soixante-et-onze"),
    (72, "soixante-douze"),
    (76, "soixante-seize"),
    (77, "soixante-dix-sept"),
    (79, "soixante-dix-neuf"),
    (170, "cent soixante-dix"),
    (71_000, "soixante-et-onze mille"),
]


@pytest.mark.parametrize(("nombre", "attendu"), SOIXANTE_DIX)
def test_epeler_soixante_dix_au_lieu_de_septante(nombre, attendu):
    assert epeler(nombre, Variante(septante=False)) == attendu


QUATRE_VINGT = [
    (80, "quatre-vingts"),
    (81, "quatre-vingt-un"),
    (85, "quatre-vingt-cinq"),
    (89, "quatre-vingt-neuf"),
    (180, "cent quatre-vingts"),
    (280, "deux cent quatre-vingts"),
    # "vingt" reste invariable devant "mille"
    (80_000, "quatre-vingt mille"),
    (81_000, "quatre-vingt-un mille"),
    (80_080, "quatre-vingt mille quatre-vingts"),
]


@pytest.mark.parametrize(("nombre", "attendu"), QUATRE_VINGT)
def test_epeler_quatre_vingt_au_lieu_de_huitante(nombre, attendu):
    assert epeler(nombre, Variante(huitante=False)) == attendu


QUATRE_VINGT_DIX = [
    (90, "quatre-vingt-dix"),
    (91, "quatre-vingt-onze"),
    (92, "quatre-vingt-douze"),
    (97, "quatre-vingt-dix-sept"),
    (99, "quatre-vingt-dix-neuf"),
    (190, "cent quatre-vingt-dix"),
    (90_000, "quatre-vingt-dix mille"),
    (91_091, "quatre-vingt-onze mille quatre-vingt-onze"),
]


@pytest.mark.parametrize(("nombre", "attendu"), QUATRE_VINGT_DIX)
def test_epeler_quatre_vingt_dix_au_lieu_de_nonante(nombre, attendu):
    assert epeler(nombre, Variante(nonante=False)) == attendu


@pytest.mark.parametrize(
    ("variante", "nombre", "attendu"),
    [
        (FRANCE, 71_080, "soixante-et-onze mille quatre-vingts"),
        (
            FRANCE,
            999_999,
            "neuf cent quatre-vingt-dix-neuf mille neuf cent quatre-vingt-dix-neuf",
        ),
        (BELGIQUE, 70, "septante"),
        (BELGIQUE, 80, "quatre-vingts"),
        (BELGIQUE, 91, "nonante-et-un"),
        (SUISSE, 81, "huitante-et-un"),
    ],
)
def test_epeler_avec_les_variantes_predefinies(variante, nombre, attendu):
    assert epeler(nombre, variante) == attendu
