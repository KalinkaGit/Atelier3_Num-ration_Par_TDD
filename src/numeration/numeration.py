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


def epeler(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre``."""
    if nombre >= 17:
        return "dix-" + NOMBRES_SIMPLES[nombre - 10]
    return NOMBRES_SIMPLES[nombre]
