# tp1-science-ouverte

**TP 1 – Développement collaboratif et open science**
Module *Logiciels Libres et Open Source (LLOS)* · Master 1 · Département d'agronomie · Université Mohamed Khider – Biskra · 2025/2026

## Objectif scientifique
Déterminer la température optimale (25, 30 ou 37 °C) de croissance d'une bactérie PGPR
(*Pseudomonas fluorescens*) à partir de courbes de densité optique (DO600), avec une
analyse **entièrement reproductible**.

> Les données sont **simulées** (modèle logistique + bruit, graine fixe) par
> `scripts/generer_donnees.py`, avec des défauts volontaires pour exercer le nettoyage.

## Résultat principal
| Température | µmax (h⁻¹) | Temps de génération (h) | DO max |
|---|---|---|---|
| 25 °C | 0,33 ± 0,02 | 2,13 ± 0,13 | 1,63 |
| **30 °C** | **0,52 ± 0,07** | **1,36 ± 0,18** | **1,99** |
| 37 °C | 0,29 ± 0,01 | 2,43 ± 0,06 | 1,16 |

30 °C est la température optimale (ANOVA sur µmax : p < 0,001).

## Structure du projet
```
tp1-science-ouverte/
├── README.md
├── .gitignore                 # modèle Python officiel de GitHub
├── requirements.txt           # dépendances (reproductibilité)
├── donnees/
│   ├── croissance_bacterienne_brute.csv
│   └── croissance_bacterienne_propre.csv   # produit par le notebook
├── notebooks/
│   └── analyse_donnees.ipynb  # analyse narrative complète
├── scripts/
│   ├── config.py              # chemins et paramètres centralisés
│   └── generer_donnees.py     # génération des données brutes
└── resultats/                 # figures et tableaux produits par le notebook
```

## Reproduire l'analyse
```bash
git clone https://github.com/<utilisateur>/tp1-science-ouverte.git
cd tp1-science-ouverte
pip install -r requirements.txt
python scripts/generer_donnees.py
jupyter nbconvert --to notebook --execute --inplace notebooks/analyse_donnees.ipynb
```
Ou ouvrir le notebook avec `jupyter notebook` et faire *Kernel → Restart & Run All*.

## Workflow Git utilisé
1. Création du dépôt sur GitHub (README + `.gitignore` Python), puis `git clone`.
2. Travail sur la branche `feature/analyse-donnees` (`git checkout -b`).
3. Commits explicites, `git push origin feature/analyse-donnees`.
4. Issue #1 : *Ajouter un fichier requirements.txt* → corrigée sur la branche.
5. Pull Request #2 vers `main`, revue, puis fusion (merge).

## Licence
Code sous licence MIT ; données et figures sous CC-BY 4.0.
