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

# Mots des dizaines, indexés par le chiffre des dizaines.
DIZAINES = (
    "",
    "dix",
    "vingt",
    "trente",
    "quarante",
    "cinquante",
    "soixante",
    "septante",
    "huitante",
    "nonante",
)


def _composer(*mots: str) -> str:
    """Relie les mots d'un nombre composé par des traits d'union."""
    return "-".join(mots)


def _moins_de_cent(nombre: int) -> str:
    """Épelle un nombre de 1 à 99."""
    if nombre < len(NOMBRES_SIMPLES):
        return NOMBRES_SIMPLES[nombre]
    dizaine, unite = divmod(nombre, 10)
    mots = [DIZAINES[dizaine]]
    if unite == 1:
        mots.append("et")
    if unite:
        mots.append(NOMBRES_SIMPLES[unite])
    return _composer(*mots)


def _multiple(multiplicateur: str | None, mot: str) -> list[str]:
    """Mots d'un multiple de ``mot`` ; le multiplicateur « un » ne s'écrit pas."""
    return [mot] if multiplicateur is None else [multiplicateur, mot]


def _moins_de_mille(nombre: int) -> str:
    """Épelle un nombre de 1 à 999 : la centaine puis le reste, séparés d'espaces."""
    centaine, reste = divmod(nombre, 100)
    mots = []
    if centaine:
        multiplicateur = NOMBRES_SIMPLES[centaine] if centaine > 1 else None
        mots += _multiple(multiplicateur, "cent")
        if centaine > 1 and not reste:
            mots[-1] = "cents"
    if reste:
        mots.append(_moins_de_cent(reste))
    return " ".join(mots)


def epeler(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre``."""
    if nombre == 0:
        return NOMBRES_SIMPLES[0]
    return _moins_de_mille(nombre)
