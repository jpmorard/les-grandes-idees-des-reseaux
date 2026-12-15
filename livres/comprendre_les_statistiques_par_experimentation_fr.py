"""Comprendre les statistiques par l’expérimentation, pages 49 à 58, 67 à 68.

Depuis le répertoire livres, lancer avec Python 3.9 ou ultérieur.
Aucune dépendance externe. Les exemples sont synthétiques, sauf les
observations de F. J. Anscombe (Graphs in Statistical Analysis, 1973).
https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/anscombe.html
"""
from collections import Counter
from itertools import combinations, product
from math import comb, log2, sqrt
from random import Random
from statistics import mean, median, pstdev


def histogramme(delais, largeur=10):
    """Effectifs des classes de largeur 10 ou 20 ms entre 0 inclus et 40 exclu."""
    return [sum(a <= x < a + largeur for x in delais) for a in range(0, 40, largeur)]


def resume(delais):
    return mean(delais), median(delais)


def frequences(n=10000, graine=83):
    """Fréquences cumulées d’une perte de probabilité 0,1."""
    hasard = Random(graine)
    pertes = 0
    resultat = []
    for i in range(1, n + 1):
        pertes += hasard.random() < 0.1
        resultat.append(pertes / i)
    return resultat


def binomiale(n, p):
    """Probabilité de k succès, k allant de 0 à n."""
    return [comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)]


def moyenne_standardisee(n, p=0.25):
    """Chaque couple contient une valeur centrée réduite et sa masse."""
    return [((k - n*p) / sqrt(n*p*(1-p)), masse)
            for k, masse in enumerate(binomiale(n, p))]


def queue(n, seuil, p=0.5):
    return sum(binomiale(n, p)[seuil:])


def quartet():
    x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
    return [
        (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
        (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
        (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
        ([8]*7 + [19] + [8]*3,
         [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
    ]


def ajustement(x, y):
    dx = [a - mean(x) for a in x]
    dy = [b - mean(y) for b in y]
    xx = sum(a*a for a in dx)
    yy = sum(b*b for b in dy)
    xy = sum(a*b for a, b in zip(dx, dy))
    if not xx or not yy:
        raise ValueError("Corrélation indéfinie pour une variable constante.")
    pente = xy / xx
    return mean(x), mean(y), xy / sqrt(xx*yy), pente, mean(y) - pente*mean(x)

def bootstrap(delais):
    """Énumération avec remise réservée aux très petits échantillons."""
    if not 1 <= len(delais) <= 6:
        raise ValueError("Choisir un à six délais pour cette énumération.")
    return [mean(t) for t in product(delais, repeat=len(delais))]


def permutations(delais, taille):
    """Réaffecter les observations sans remise, à effectifs fixes."""
    for indices in combinations(range(len(delais)), taille):
        a = [v for i, v in enumerate(delais) if i in indices]
        b = [v for i, v in enumerate(delais) if i not in indices]
        yield mean(b) - mean(a)


def puissance(n, probabilite=0.75, alpha=0.05):
    """Test unilatéral exact contre une probabilité supérieure à 0,5."""
    seuil = next(k for k in range(n+2) if queue(n, k) <= alpha)
    return seuil, queue(n, seuil), queue(n, seuil, probabilite)


def famille(m, alpha=0.05):
    return 1 - (1-alpha)**m, alpha/m


def entropie_croisee(p, q):
    return -p*log2(q) - (1-p)*log2(1-q)


def descente(pas, iterations=4):
    valeurs = [0]
    for _ in range(iterations):
        valeurs.append(valeurs[-1] - pas*2*(valeurs[-1]-20))
    return valeurs


if __name__ == "__main__":
    print("49. Effectifs :", histogramme([15]*10), histogramme([5]*5 + [25]*5))
    print("50. Moyenne et médiane :", resume([10]*9 + [100]), resume([10]*9))
    f = frequences()
    print("51. Fréquences :", [(n, f[n-1]) for n in (10, 100, 1000, 10000)])
    for n in (4, 64):
        print("52. Taille et masse entre −1 et 1 :", n,
              sum(m for z, m in moyenne_standardisee(n) if abs(z) <= 1))
    print("53. Valeurs p :", queue(10, 9), queue(10, 8))
    for x, y in quartet():
        print("54. Moyennes, corrélation, pente, constante :", ajustement(x, y))
    b = sorted(bootstrap([10, 10, 10, 30]))
    print("55. Moyennes et effectifs :", sorted(Counter(b).items()), "écart-type :", pstdev(b))
    d = list(permutations([10, 11, 12, 16, 17, 18], 3))
    print("56. Écarts :", sorted(d), "valeur p :", sum(abs(v) >= 6 for v in d)/len(d))
    for n in (10, 20, 40):
        print("57. Taille, seuil, risque réel sous H0, puissance :", n, puissance(n))
    print("58. Risque familial et seuil corrigé :", famille(20))
    h = entropie_croisee(0.25, 0.25)
    print("67. Entropie, coût à 50 %, excès :", h, entropie_croisee(0.25, 0.5), 1-h)
    for pas in (0.25, 0.5, 1, 1.1):
        print("68. Pas et estimations :", pas, descente(pas))

    print("Variantes des exercices")
    print("49. Pas de 20 ms :", histogramme([15]*10, 20), histogramme([5]*5 + [25]*5, 20))
    print("50. Délai extrême :", resume([10]*9 + [1000]))
    print("51. Une perte de plus :", 14/101)
    print("53. Test bilatéral :", 2*queue(10, 9))
    x, y = quartet()[3]
    print("54. Abscisses restantes :", set(x) - {19})
    print("56. Quatre essais par groupe :", 2/comb(8, 4))
    print("57. Effet réduit :", puissance(40, 0.60))
    print("58. Cinq tests :", famille(5))
    print("67. Modèle C :", entropie_croisee(0.25, 0.75))
    print("68. Oscillations amorties :", descente(0.75))
