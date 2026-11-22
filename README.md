# Calculator

Un module Python simple fournissant les opérations arithmétiques de base (`add`, `sub`, `mul`, `div`).

## Installation et environnement de développement

### 1. Créer et activer un environnement virtuel (`venv`)

À la racine du projet :

```bash
# Création de l'environnement virtuel
python -m venv .venv

# Activation sous Linux / macOS :
source .venv/bin/activate

# Activation sous Windows (PowerShell) :
.venv\Scripts\Activate.ps1

# Activation sous Windows (Invite de commandes / CMD) :
.venv\Scripts\activate.bat
```

### 2. Installer le module et les outils de développement

Une fois l'environnement virtuel activé, installez le package en mode éditable avec ses dépendances de test et de build (`pytest`, `build`) :

```bash
pip install -e ".[dev]"
```

## Utilisation

```python
from calculator import add, div, mul, sub

print(add(2, 3))  # 5
print(sub(10, 4))  # 6
print(mul(3, 5))  # 15
print(div(10, 2))  # 5.0
```

## Lancer les tests (`pytest`)

Pour exécuter la suite de tests unitaires :

```bash
pytest
```

Pour un affichage détaillé de chaque test :

```bash
pytest -v
```

## Construire le module (Build)

Pour générer les fichiers de distribution (`.whl` et `.tar.gz`) dans le dossier `dist/` :

```bash
python -m build
```

## Installation dans un autre projet via Git

Ce module peut être installé directement depuis son dépôt Git :

```bash
pip install git+https://github.com/fredericgerardhepl/calculator.git
```

Ou pour une version spécifique (tag Git) :

```bash
pip install git+https://github.com/fredericgerardhepl/calculator.git@v0.1.0
```
