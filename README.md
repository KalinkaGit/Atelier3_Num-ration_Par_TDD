# Atelier 3 - Numération par TDD

Module Python qui épelle les nombres entiers de 0 à 999 999 en toutes lettres,
en français, développé intégralement en TDD.

```python
from numeration import BELGIQUE, FRANCE, Variante, epeler

epeler(321)  # 'trois cent vingt-et-un'
epeler(91)  # 'nonante-et-un'        (Suisse, par défaut)
epeler(80, BELGIQUE)  # 'quatre-vingts'
epeler(71_080, FRANCE)  # 'soixante-et-onze mille quatre-vingts'
epeler(70, Variante(septante=False))  # 'soixante-dix'
```

## Démarche TDD

Chaque itération donne lieu à **trois commits**, repérables à leur préfixe :

| Phase        | Préfixe de commit         | Contenu                                         |
|--------------|---------------------------|-------------------------------------------------|
| Red          | `test(etape-N): [RED]`    | nouveau test, qui échoue                        |
| Green        | `feat(etape-N): [GREEN]`  | changement minimal pour que tous les tests passent |
| Refactor     | `refactor(etape-N): [REFACTOR]` | remaniement (DRY), tests toujours verts   |

```bash
git log --oneline --reverse
```

Itérations réalisées :

1. **Dizaines** : 0 à 16, 17 à 19, vingt, 30 à 99 (septante, huitante, nonante), « -et-un ».
2. **Centaines** : 100 à 199, autres centaines, pluriel de « cents » pour les centaines piles.
3. **Milliers** : 1000 à 1999, 2000 à 9999, dizaines et centaines de milliers
   (« deux cent mille » : « cent » invariable devant « mille »), bornes.
4. **Options multi-francophones** : « soixante-dix », « quatre-vingt(s) »,
   « quatre-vingt-dix », puis variantes prédéfinies `SUISSE`, `BELGIQUE`, `FRANCE`.

## Conception

`epeler` découpe le nombre en tranches réutilisées à chaque niveau :

- `_moins_de_cent` : mots simples, dizaines, liaison « -et- », base vingt ;
- `_moins_de_mille` : centaine + reste ;
- `_multiple` : règle commune à « cent » et « mille » (« un » implicite,
  multiplicateur épelé par `_moins_de_mille`, ce qui réutilise dizaines et
  centaines pour les milliers) ;
- le drapeau `final` porte la règle d'accord commune à « cents » et
  « quatre-vingts » : pluriel seulement en fin de nombre.

Les écritures régionales sont décrites par un objet immuable `Variante` et la
table `BASE_VINGT` (70 = soixante + 10, 80 = quatre-vingt, 90 = quatre-vingt + 10).

## Prérequis et installation

[uv](https://docs.astral.sh/uv/) gère Python, l'environnement et les dépendances.

```bash
uv sync
uv run pre-commit install
```

## Tests et couverture (lignes + branches)

```bash
uv run pytest
uv run pytest --cov --cov-branch --cov-report=term-missing
```

## Qualité du code

```bash
uv run pre-commit run --all-files
uv run ruff check
uv run ruff format
```
