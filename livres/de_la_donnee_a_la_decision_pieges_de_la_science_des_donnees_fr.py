"""Sept expériences du guide Lire les mathématiques de l’IA, pages 42 à 48.

Python 3.9 ou ultérieur, bibliothèque standard. Exécuter le fichier pour
voir les résultats, puis modifier les appels dans la section finale.
Les données sont fictives. Chaque fonction peut aussi être importée.
"""
from math import comb
from statistics import mean, pvariance


def selection(repetitions):
    """Chaque répétition reproduit le même déséquilibre de collecte."""
    total = repetitions * 100
    return total, repetitions * (90 * 10 + 10 * 50) / total


def silences(pertes_inconnues):
    """Une sonde par site, une observation binaire par sonde."""
    if not 0 <= pertes_inconnues <= 20:
        raise ValueError("Il y a vingt réponses manquantes.")
    return (4 + pertes_inconnues) / 100


def ponderation(part_pointe):
    return (1 - part_pointe) * 10 + part_pointe * 50


def decomposition(predictions, cible=20):
    """Les répétitions équiprobables portent sur une même entrée."""
    biais = mean(predictions) - cible
    variance = pvariance(predictions)
    erreur = mean((x - cible) ** 2 for x in predictions)
    assert erreur == biais**2 + variance
    return biais, variance, erreur


def effet(traite, temoin):
    """Deux paires (avant, après), en millisecondes."""
    return (traite[1] - traite[0]) - (temoin[1] - temoin[0])


def derive(part_pointe, erreur_pointe=0.25):
    return (1 - part_pointe) * 0.05 + part_pointe * erreur_pointe


def test_apparie(gains, pertes):
    """Test exact de McNemar bilatéral, sur les seuls désaccords."""
    n = gains + pertes
    queue = sum(comb(n, k) for k in range(min(gains, pertes) + 1))
    return min(1.0, 2 * queue / 2**n)


if __name__ == "__main__":
    for r in (1, 10_000):
        n, valeur = selection(r)
        print(f"1. {n} observations : {valeur:g} ms")
    for k in (0, 10, 20):
        print(f"2. {k} pertes parmi les silences : {silences(k):.0%}")
    for part in (0.1, 0.4, 0.5):
        print(f"3. Part en pointe {part:.0%} : {ponderation(part):g} ms")
    for modele, valeurs in (("lissé", [22, 22, 22, 22]),
                            ("souple", [14, 18, 22, 26])):
        b, v, e = decomposition(valeurs)
        print(f"4. Modèle {modele} : biais {b} ms, variance {v} ms², erreur quadratique moyenne {e} ms²")
    for apres in (34, 30):
        print(f"5. Témoin après {apres} ms : effet estimé {effet((50, 38), (40, apres))} ms")
    for part, taux in ((0.1, 0.25), (0.6, 0.25), (0.6, 0.35)):
        print(f"6. Pointe {part:.0%}, erreur en pointe {taux:.0%} : erreur globale {derive(part, taux):.0%}")
    for g, p in ((20, 0), (60, 40)):
        print(f"7. {g} gains, {p} pertes sur 1 000 : écart {(g-p)/10:g} points, p = {test_apparie(g, p):.8f}")
