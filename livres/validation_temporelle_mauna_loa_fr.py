"""Comparer trois prévisions annuelles sur les mesures NOAA GML du Mauna Loa.

Source https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt
Moyennes mensuelles en parties par million, sans correction saisonnière.
Python 3.9 ou ultérieur. Exécuter sans option avant de demander --test.
"""

import argparse
import csv
from math import isfinite
from pathlib import Path
from statistics import mean

FICHIER = Path(__file__).with_name("co2_mensuel_mauna_loa_2016_2021.csv")


def lire(fin):
    valeurs = []
    with FICHIER.open(encoding="utf-8") as flux:
        for ligne in csv.DictReader(flux):
            an, mois = int(ligne["annee"]), int(ligne["mois"])
            if an > fin:
                continue
            attendu = (2016 + len(valeurs) // 12, 1 + len(valeurs) % 12)
            if (an, mois) != attendu:
                raise ValueError(f"Mois manquant ou doublon, mois attendu {attendu}")
            valeur = float(ligne["co2_ppm"])
            if not isfinite(valeur) or valeur <= 0 or int(ligne["jours"]) <= 0:
                raise ValueError(f"Mesure à contrôler en {an}-{mois}")
            valeurs.append(valeur)
    if len(valeurs) != 12 * (fin - 2015):
        raise ValueError("Série incomplète")
    return valeurs


def prevoir(passe):
    hausses = [v - u for u, v in zip(passe, passe[12:])]
    corrections = {"A": 0, "B": mean(hausses), "C": mean(hausses[-12:])}
    return {k: [v + c for v in passe[-12:]] for k, c in corrections.items()}


def erreur(reel, prevu):
    if len(reel) != 12 or len(prevu) != 12:
        raise ValueError("Douze mois attendus")
    return mean(abs(y - p) for y, p in zip(reel, prevu))


def comparer(test=False):
    serie = lire(2020)
    scores = {k: [] for k in "ABC"}
    for i in (36, 48):
        for k, previsions in prevoir(serie[:i]).items():
            scores[k].append(erreur(serie[i : i + 12], previsions))
    for k, valeurs in scores.items():
        print(
            f"{k} en ppm   2019 {valeurs[0]:.3f}   2020 {valeurs[1]:.3f}   moyenne {mean(valeurs):.3f}"
        )
    choix = min(scores, key=lambda k: mean(scores[k]))
    print("Règle retenue", choix)
    if test:
        previsions = prevoir(serie)
        reel = lire(2021)[-12:]
        for k in dict.fromkeys(("A", choix)):
            print(f"Test 2021   {k}   {erreur(reel, previsions[k]):.3f} ppm")
        for m, (y, p) in enumerate(zip(reel, previsions[choix]), 1):
            print(
                f"Mois {m:02d}   mesure {y:.2f}   prévision {p:.3f}   erreur absolue {abs(y - p):.3f}"
            )
    return choix


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument(
        "--test", action="store_true", help="Révéler les résultats de 2021"
    )
    comparer(options.parse_args().test)
