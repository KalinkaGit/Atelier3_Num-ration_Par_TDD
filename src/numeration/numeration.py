"""Épellation des nombres entiers en toutes lettres (français)."""

from dataclasses import dataclass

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


QUATRE_VINGT = "quatre-vingt"

# Écriture en base vingt des dizaines 70, 80 et 90, utilisée quand la variante
# n'emploie pas septante / huitante / nonante : (mot, unités reportées).
# Ex. : 72 = soixante + 12, 97 = quatre-vingt + 17.
BASE_VINGT = {7: ("soixante", 10), 8: (QUATRE_VINGT, 0), 9: (QUATRE_VINGT, 10)}


@dataclass(frozen=True)
class Variante:
    """Choix régionaux d'écriture des dizaines (par défaut : formulation suisse)."""

    septante: bool = True
    huitante: bool = True
    nonante: bool = True

    def en_base_vingt(self, dizaine: int) -> bool:
        """Indique si ``dizaine`` s'écrit en base vingt dans cette variante."""
        mot_propre = {7: self.septante, 8: self.huitante, 9: self.nonante}
        return not mot_propre.get(dizaine, True)


# Variantes prédéfinies
SUISSE = Variante()  # septante, huitante, nonante
BELGIQUE = Variante(huitante=False)  # septante, quatre-vingts, nonante
FRANCE = Variante(septante=False, huitante=False, nonante=False)


def _composer(*mots: str) -> str:
    """Relie les mots d'un nombre composé par des traits d'union."""
    return "-".join(mots)


def _moins_de_cent(nombre: int, variante: Variante, final: bool) -> str:
    """Épelle un nombre de 1 à 99."""
    if nombre < len(NOMBRES_SIMPLES):
        return NOMBRES_SIMPLES[nombre]
    dizaine, unite = divmod(nombre, 10)
    if variante.en_base_vingt(dizaine):
        mot, report = BASE_VINGT[dizaine]
        unite += report
    else:
        mot = DIZAINES[dizaine]
    if mot == QUATRE_VINGT:
        # Jamais de « et » ; « vingt » s'accorde comme « cent » (multiplié, final).
        mots = [mot + "s" if final and not unite else mot]
    else:
        mots = [mot, "et"] if unite in (1, 11) else [mot]
    if unite:
        mots.append(_moins_de_cent(unite, variante, final))
    return _composer(*mots)


def _multiple(multiplicateur: int, mot: str, variante: Variante) -> list[str]:
    """Mots de ``multiplicateur`` × ``mot`` (cent, mille).

    Le multiplicateur « un » ne s'écrit pas (« cent », « mille ») ; les autres
    sont épelés avec les règles des nombres de 1 à 999.
    """
    if multiplicateur == 0:
        return []
    if multiplicateur == 1:
        return [mot]
    return [_moins_de_mille(multiplicateur, variante, final=False), mot]


def _centaines(centaine: int, variante: Variante, final: bool) -> list[str]:
    """« cent » ne prend un « s » que multiplié et en fin de nombre."""
    mot = "cents" if centaine > 1 and final else "cent"
    return _multiple(centaine, mot, variante)


def _moins_de_mille(nombre: int, variante: Variante, final: bool = True) -> str:
    """Épelle un nombre de 1 à 999.

    ``final`` indique si ce nombre termine l'écriture : il est faux pour un
    multiplicateur de « mille », devant lequel « cent » et « vingt » restent
    invariables.
    """
    centaine, reste = divmod(nombre, 100)
    mots = _centaines(centaine, variante, final=final and not reste)
    if reste:
        mots.append(_moins_de_cent(reste, variante, final))
    return " ".join(mots)


def epeler(nombre: int, variante: Variante = SUISSE) -> str:
    """Retourne l'écriture en toutes lettres de ``nombre`` (0 à ``MAXIMUM``).

    ``variante`` choisit l'écriture régionale des dizaines 70, 80 et 90
    (``SUISSE`` par défaut, ``BELGIQUE``, ``FRANCE`` ou toute ``Variante``).
    Lève ``ValueError`` si ``nombre`` est hors de ces bornes.
    """
    if not 0 <= nombre <= MAXIMUM:
        raise ValueError(
            f"{nombre} doit être compris entre 0 et {MAXIMUM:_}".replace("_", " ")
        )
    if nombre == 0:
        return NOMBRES_SIMPLES[0]
    millier, reste = divmod(nombre, 1000)
    mots = _multiple(millier, "mille", variante)  # « mille » est invariable
    if reste:
        mots.append(_moins_de_mille(reste, variante))
    return " ".join(mots)
