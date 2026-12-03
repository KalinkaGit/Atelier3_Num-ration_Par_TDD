"""Épellation des nombres entiers en toutes lettres (français)."""

# Nombres de 0 à 16 : mots simples, indexés par leur valeur.
NOMBRES_SIMPLES = (
    "zéro",
    "un",
    "deux",
    "trois",
    "quatre",
    "cinq",
    "six",
    "sept",
    "huit",
    "neuf",
    "dix",
    "onze",
    "douze",
    "treize",
    "quatorze",
    "quinze",
    "seize",
)


def _composer(*mots: str) -> str:
    """Relie les mots d'un nombre composé par des traits d'union."""
    return "-".join(mots)


def epeler(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre``."""
    if nombre < len(NOMBRES_SIMPLES):
        return NOMBRES_SIMPLES[nombre]
    if nombre == 20:
        return "vingt"
    if nombre > 20:
        return _composer("vingt", NOMBRES_SIMPLES[nombre % 10])
    return _composer(NOMBRES_SIMPLES[10], NOMBRES_SIMPLES[nombre % 10])
