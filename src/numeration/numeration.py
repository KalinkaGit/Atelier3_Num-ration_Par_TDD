"""Épellation des nombres entiers en toutes lettres (français)."""


def epeler(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre``."""
    mots = {
        0: "zéro",
        1: "un",
        2: "deux",
        3: "trois",
        4: "quatre",
        5: "cinq",
        6: "six",
        7: "sept",
        8: "huit",
        9: "neuf",
        10: "dix",
        11: "onze",
        12: "douze",
        13: "treize",
        14: "quatorze",
        15: "quinze",
        16: "seize",
    }
    return mots[nombre]
