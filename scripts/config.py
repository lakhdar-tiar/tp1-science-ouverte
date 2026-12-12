"""Configuration centrale du projet (chemins et paramètres d'analyse).

Tous les scripts et le notebook lisent leurs paramètres ici, afin qu'une
seule modification suffise pour relancer l'analyse de façon reproductible.
"""
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
DOSSIER_DONNEES = RACINE / "donnees"
DOSSIER_RESULTATS = RACINE / "resultats"
FICHIER_BRUT = DOSSIER_DONNEES / "croissance_bacterienne_brute.csv"

GRAINE_ALEATOIRE = 2025          # graine fixe -> mêmes données à chaque exécution
TEMPERATURES = [25, 30, 37]      # °C
REPETITIONS = 3                  # réplicats biologiques par température
TEMPS_H = list(range(0, 25, 2))  # mesures toutes les 2 h, de 0 à 24 h
DO_MIN, DO_MAX = 0.0, 3.0        # plage physiquement plausible de la DO600
FENETRE_PENTE = 3                # nb de points pour le calcul de µmax
