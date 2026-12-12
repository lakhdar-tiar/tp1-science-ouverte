"""Génère le jeu de données brut (simulé) de croissance bactérienne.

Contexte agronomique : croissance d'une bactérie PGPR (Pseudomonas fluorescens)
en milieu liquide à trois températures. La densité optique (DO600) suit un
modèle logistique, auquel on ajoute un bruit de mesure et des défauts réalistes
(valeurs manquantes, virgules décimales, étiquettes incohérentes, doublons,
valeur aberrante) pour exercer le nettoyage avec Pandas.

Usage :  python scripts/generer_donnees.py
"""
import numpy as np
import pandas as pd
from config import (FICHIER_BRUT, GRAINE_ALEATOIRE, TEMPERATURES,
                    REPETITIONS, TEMPS_H)

# Paramètres "vrais" du modèle logistique par température
PARAMS = {25: dict(K=1.6, mu=0.38, lag=3.0),
          30: dict(K=1.9, mu=0.55, lag=2.0),
          37: dict(K=1.2, mu=0.30, lag=4.0)}
DO0 = 0.05


def logistique(t, K, mu, lag):
    """Modèle logistique avec phase de latence (DO600 en fonction du temps)."""
    t_eff = np.clip(t - lag, 0, None)
    return K / (1 + (K / DO0 - 1) * np.exp(-mu * t_eff))


def main():
    rng = np.random.default_rng(GRAINE_ALEATOIRE)
    t = np.array(TEMPS_H, dtype=float)
    lignes = []
    for temp in TEMPERATURES:
        for rep in range(1, REPETITIONS + 1):
            do = logistique(t, **PARAMS[temp])
            do = do * rng.normal(1, 0.04, t.size) + rng.normal(0, 0.005, t.size)
            for ti, di in zip(t, do):
                lignes.append({"Temps_h": int(ti), "Temperature": f"{temp}°C",
                               "Repetition": rep, "DO600": round(float(di), 4)})
    df = pd.DataFrame(lignes)

    # --- Défauts volontaires (données "de terrain") ---
    df["DO600"] = df["DO600"].astype(object)
    idx = rng.choice(df.index, 6, replace=False)
    df.loc[idx[:4], "DO600"] = np.nan                       # valeurs manquantes
    df.loc[idx[4:], "DO600"] = df.loc[idx[4:], "DO600"].map(
        lambda v: str(v).replace(".", ","))                 # virgule décimale
    i30 = df[df.Temperature == "30°C"].sample(8, random_state=1).index
    df.loc[i30, "Temperature"] = "30 C"                     # étiquette incohérente
    i_esp = df[df.Temperature != "30 C"].sample(4, random_state=2).index
    df.loc[i_esp, "Temperature"] = df.loc[i_esp, "Temperature"].str.replace("°C", " °C")
    df.loc[(df.Temps_h == 14) & (df.Temperature.str.startswith("25")) & (df.Repetition == 2), "DO600"] = 15.2  # aberrante
    df = pd.concat([df, df.sample(3, random_state=3)])     # doublons
    df = df.sample(frac=1, random_state=4).reset_index(drop=True)  # ordre mélangé

    FICHIER_BRUT.parent.mkdir(exist_ok=True)
    df.to_csv(FICHIER_BRUT, index=False)
    print(f"{len(df)} lignes écrites dans {FICHIER_BRUT}")


if __name__ == "__main__":
    main()
