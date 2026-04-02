# Projet APP5

Ce dossier contient le travail du projet de reconnaissance de panneaux de signalisation.

## Structure

- `CORRECTED_APP5_projet_consignes_cleaned.md` : extraction exploitable des consignes.
- `partie1_dataset.ipynb` : notebook de travail pour la partie 1.
- `src/part1_dataset.py` : fonctions utilitaires pour charger et analyser GTSRB.
- `requirements_part1.txt` : dépendances minimales pour lancer la partie 1.
- `outputs/` : graphiques, tableaux et exports produits pendant l'analyse.

## Partie 1

Objectif :
- décrire le dataset GTSRB ;
- présenter le split ;
- analyser la qualité des données ;
- identifier les prétraitements utiles.

## Installation conseillée

```bash
python3 -m venv .venv_project
source .venv_project/bin/activate
pip install -r projet/requirements_part1.txt
```

## Lancement

Ouvrir [partie1_dataset.ipynb](/mnt/c/Users/takot/Downloads/Traitement_image_App5/projet/partie1_dataset.ipynb) dans Jupyter, ou importer les fonctions depuis `src/part1_dataset.py`.
