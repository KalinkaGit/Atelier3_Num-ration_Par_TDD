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


def _centaines(centaine: int, pile: bool) -> list[str]:
    """Mots de la centaine : « cent » ne prend un « s » que multiplié et pile."""
    if centaine == 0:
        return []
    if centaine == 1:
        return ["cent"]
    return [NOMBRES_SIMPLES[centaine], "cents" if pile else "cent"]


def _moins_de_mille(nombre: int, accord: bool = True) -> str:
    """Épelle un nombre de 1 à 999 : la centaine puis le reste, séparés d'espaces."""
    centaine, reste = divmod(nombre, 100)
    mots = _centaines(centaine, pile=accord and not reste)
    if reste:
        mots.append(_moins_de_cent(reste))
    return " ".join(mots)


def _milliers(millier: int) -> list[str]:
    """Mots du millier : « mille » est invariable et « un mille » ne se dit pas."""
    if millier == 0:
        return []
    if millier == 1:
        return ["mille"]
    return [_moins_de_mille(millier, accord=False), "mille"]


def epeler(nombre: int) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre``."""
    if nombre == 0:
        return NOMBRES_SIMPLES[0]
    millier, reste = divmod(nombre, 1000)
    mots = _milliers(millier)
    if reste:
        mots.append(_moins_de_mille(reste))
    return " ".join(mots)
