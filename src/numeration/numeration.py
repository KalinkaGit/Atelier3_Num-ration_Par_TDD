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

# Plus grand nombre épelable : au-delà, il faudrait gérer « million ».
MAXIMUM = 999_999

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


def _moins_de_cent(
    nombre: int, septante: bool = True, huitante: bool = True, final: bool = True
) -> str:
    """Épelle un nombre de 1 à 99."""
    if nombre < len(NOMBRES_SIMPLES):
        return NOMBRES_SIMPLES[nombre]
    dizaine, unite = divmod(nombre, 10)
    if dizaine == 8 and not huitante:
        if unite == 0:
            return "quatre-vingts" if final else "quatre-vingt"
        return _composer("quatre-vingt", _moins_de_cent(unite))
    if dizaine == 7 and not septante:
        # Compte en base vingt : 7x = soixante + 1x (soixante-douze).
        dizaine, unite = dizaine - 1, unite + 10
    mots = [DIZAINES[dizaine]]
    if unite in (1, 11):
        mots.append("et")
    if unite:
        mots.append(_moins_de_cent(unite))
    return _composer(*mots)


def _multiple(
    multiplicateur: int, mot: str, septante: bool = True, huitante: bool = True
) -> list[str]:
    """Mots de ``multiplicateur`` × ``mot`` (cent, mille).

    Le multiplicateur « un » ne s'écrit pas (« cent », « mille ») ; les autres
    sont épelés avec les règles des nombres de 1 à 999.
    """
    if multiplicateur == 0:
        return []
    if multiplicateur == 1:
        return [mot]
    return [
        _moins_de_mille(
            multiplicateur, final=False, septante=septante, huitante=huitante
        ),
        mot,
    ]


def _centaines(centaine: int, final: bool) -> list[str]:
    """« cent » ne prend un « s » que multiplié et en fin de nombre."""
    return _multiple(centaine, "cents" if centaine > 1 and final else "cent")


def _moins_de_mille(
    nombre: int, final: bool = True, septante: bool = True, huitante: bool = True
) -> str:
    """Épelle un nombre de 1 à 999.

    ``final`` indique si ce nombre termine l'écriture : il est faux pour un
    multiplicateur de « mille », devant lequel « cent » reste invariable.
    """
    centaine, reste = divmod(nombre, 100)
    mots = _centaines(centaine, final=final and not reste)
    if reste:
        mots.append(_moins_de_cent(reste, septante, huitante, final))
    return " ".join(mots)


def epeler(nombre: int, septante: bool = True, huitante: bool = True) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre`` (0 à ``MAXIMUM``).

    Lève ``ValueError`` si ``nombre`` est hors de ces bornes.
    """
    if not 0 <= nombre <= MAXIMUM:
        raise ValueError(
            f"{nombre} doit être compris entre 0 et {MAXIMUM:_}".replace("_", " ")
        )
    if nombre == 0:
        return NOMBRES_SIMPLES[0]
    millier, reste = divmod(nombre, 1000)
    mots = _multiple(millier, "mille", septante, huitante)  # « mille » est invariable
    if reste:
        mots.append(_moins_de_mille(reste, septante=septante, huitante=huitante))
    return " ".join(mots)
