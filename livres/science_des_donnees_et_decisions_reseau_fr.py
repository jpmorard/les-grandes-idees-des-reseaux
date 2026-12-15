"""Science des données et décisions réseau. Python 3.9+, sans dépendance.

Exécuter le fichier seul pour les 22 expériences ou ajouter une page, par
exemple 103. Modifier les observations dans la fonction correspondante.
Toutes les données sont fictives. Les modèles préentraînés et le matériel
évoqués ne sont ni exécutés ni mesurés. Les fonctions renvoient les valeurs
des illustrations, dans les unités indiquées dans le guide.
"""
from collections import Counter
from math import ceil, log, log2, sqrt
from statistics import mean, pvariance
import argparse


def simpson(part_creuse=0.5):
    return [100*690/1100, 100*850/1100,
            90*part_creuse+60*(1-part_creuse), 80*part_creuse+50*(1-part_creuse)]


def information(x=(-1, 0, 1, 0), inverser=False):
    y = [1-v*v if inverser else v*v for v in x]
    n = len(x)
    cx, cy = Counter(x), Counter(y)
    mi = sum(c/n * log2(c*n/(cx[a]*cy[b]))
             for (a, b), c in Counter(zip(x, y)).items())
    cov = mean(a*b for a, b in zip(x, y)) - mean(x)*mean(y)
    return [cov/sqrt(pvariance(x)*pvariance(y)), mi]


def repetitions(ecart_type=12):
    return [ecart_type/sqrt(n) for n in (100, 25, 10)]


def surveillance(alpha=0.05):
    # Somme télescopique des budgets alpha / (t * (t+1)).
    return [100*sum(alpha/(t*(t+1)) for t in range(1, n+1))
            for n in (1, 2, 4, 99)]


def correction(prevalence_predite=0.08, audit=1000, manques=30, faux=10):
    return [100*prevalence_predite, 100*(prevalence_predite+(manques-faux)/audit)]


def audit(part_pointe=0.4):
    return [8, 8 + 0.9*1 + 0.1*6, 8 + (1-part_pointe)*1 + part_pointe*6]


def incertitude(centres=(10, 14), variance_interne=9):
    entre = pvariance(centres)
    return [variance_interne, entre, variance_interne + entre]


def brier(nombre=1):
    observations = [1]*nombre + [0]*(4-nombre)
    return [mean((q-y)**2 for y in observations) for q in (0.25, 0.5, 0.75)]


def conforme(alpha=0.1, centre=25):
    erreurs = sorted([4, 1, 3, 5, 2, 1, 7, 6, 9])
    rang = ceil((len(erreurs)+1)*(1-alpha))
    if not 1 <= rang <= len(erreurs):
        raise ValueError("Aucun rang fini utilisable pour cette couverture.")
    rayon = erreurs[rang-1]
    return [centre-rayon, centre, centre+rayon]


def couverture():
    return [100*81/90, 100*9/10, 100*90/90, 100*0/10]


def adaptation(pas=2, cible=0.1):
    rayon = 5
    historique = [rayon]
    for erreur in (8, 6, 3):
        rayon = max(0, rayon + pas*(int(erreur > rayon) - cible))
        historique.append(rayon)
    return historique

def contributions(base=10, charge=16, file=14, ensemble=26):
    a = ((charge-base)+(ensemble-file))/2
    b = ((file-base)+(ensemble-charge))/2
    return [base, a, b, base+a+b]


def masquage():
    # Apprendre le décalage entre deux valeurs voisines sur trois paires.
    paires = [(8, 10), (12, 14), (15, 17)]
    decalage = mean(y-x for x, y in paires)
    return [18, 18+decalage, 21]


def federation(n_a=80, n_b=20):
    return [10, 30, (10+30)/2, (10*n_a+30*n_b)/(n_a+n_b)]


def erreur(reel, predit):
    assert len(reel) == len(predit)
    return mean(abs(y-p) for y, p in zip(reel, predit))


def reference():
    reel = [12, 18, 24, 18]
    return [erreur(reel, s) for s in ([10]*4, [11, 17, 22, 18], [13, 16, 23, 16])]


def transfert(part_pics=0.25):
    def score(creux, pics):
        return creux*(1-part_pics)+pics*part_pics
    return [score(2, 10), score(3, 4), score(4, 6)]


def fuite():
    serie = [10, 14, 18, 22, 26]
    cible = serie[2:]
    return [erreur(cible, [mean(serie[i:i+2]) for i in range(3)]),
            erreur(cible, [mean(serie[i+1:i+3]) for i in range(3)])]


def rupture(reference=10, marge=1):
    cumul = 0
    trace = []
    for delai in (10, 9, 12, 14, 15, 14):
        cumul = max(0, cumul + delai-reference-marge)
        trace.append(cumul)
    return trace


def energie(repos=40):
    return [(watts-repos)*secondes/3600 for watts, secondes in [(100, 60), (160, 90)]]


def echeance(limite=50):
    lots = [[20]*90 + [80]*10, [35]*99 + [60]]
    return [100*sum(v > limite for v in lot)/len(lot) for lot in lots]


POINTS = [(4, 1), (3, 3), (5, 2), (2, 6)]


def front():
    # (erreur, énergie) : les deux coordonnées sont à minimiser.
    points = POINTS
    return [int(not any(u <= x and v <= y and (u < x or v < y)
                        for u, v in points)) for x, y in points]


def decision(cout=5):
    return [faux+cout*manques for faux, manques in [(0, 20), (12, 6), (24, 2)]]


EXPERIENCES = [simpson, information, repetitions, surveillance, correction,
               audit, incertitude, brier, conforme, couverture, adaptation,
               contributions, masquage, federation, reference, transfert,
               fuite, rupture, energie, echeance, front, decision]

LEGENDES = {
    95: ["A observé","B observé","A à parts égales","B à parts égales"],
    96: ["Pearson","Information mutuelle"],
    97: ["100 tirages","25 tirages","10 tirages"],
    98: ["Jour 1","Jour 2","Jour 4","Jour 99"],
    99: ["Modèle seul","Après contrôle"],
    100: ["Brut","Contrôle non pondéré","Contrôle pondéré"],
    101: ["Dans les modèles","Entre les modèles","Total"],
    102: ["Prévision 25 %","Prévision 50 %","Prévision 75 %"],
    103: ["Borne basse","Prévision","Borne haute"],
    104: ["A · O","A · P","B · O","B · P"],
    105: ["Départ","Après 8 ms","Après 6 ms","Après 3 ms"],
    106: ["Référence","Charge","File","Prévision"],
    107: ["Première mesure","Reconstruction","Valeur cachée"],
    108: ["Site A","Site B","Par site","Par requête"],
    109: ["Dernière valeur","Même heure hier","Modèle candidat"],
    110: ["Veille","Modèle préentraîné","Persistance"],
    111: ["Historique seul","Avec fuite"],
    112: ["1","2","3","4","5","6"],
    113: ["Modèle A","Modèle B"],
    114: ["Modèle A","Modèle B"],
    115: ["A non dominé (1 = oui)","B non dominé (1 = oui)","C non dominé (1 = oui)","D non dominé (1 = oui)"],
    116: ["Silence","Règle A","Règle B"],
}

def choix_energie(budget):
    candidats = [(e, nom) for nom, (e, wh) in zip("ABCD", POINTS) if wh <= budget]
    return min(candidats)[1] if candidats else "Aucun"


def variantes():
    """Exercices : les seules entrées modifiées sont indiquées ci-dessous."""
    return {
        95: ("A et B à 80 % de pointe", simpson(0.2)[2:]),
        96: ("Alarme inversée", information(inverser=True)),
        97: ("Dix tirages indépendants", repetitions()[-1:]),
        98: ("Seuil du quatrième soir en %", [100*0.05/(4*5)]),
        99: ("Taux corrigé en %", correction(manques=15, faux=35)[-1:]),
        100: ("Résidus manqués dans les sessions sans alerte", ["inobservables"]),
        101: ("Centres identiques", incertitude((12, 12))),
        102: ("Trois congestions, prévision de 50 %", brier(3)[1:2]),
        103: ("Bornes à 80 %", conforme(alpha=0.2)[::2]),
        104: ("A et B avec 40 % de prioritaires", [90, 100*0.6]),
        105: ("Variation après un échec et neuf succès", [round(1.8-9*0.2, 6)]),
        106: ("Contributions sans interaction", contributions(ensemble=20)[1:3]),
        107: ("Erreurs, répétition et reconstruction", [abs(x-masquage()[2]) for x in masquage()[:2]]),
        108: ("Site B seul", federation(0, 20)[-1:]),
        109: ("Réductions relatives en %", [100*(1-reference()[2]/v) for v in reference()[:2]]),
        110: ("Avec 10 % de pointes", transfert(0.10)),
        111: ("Dernière observation effectivement disponible", [10]),
        112: ("Marge de 2 ms", rupture(marge=2)),
        113: ("Énergie totale en Wh", energie(repos=0)),
        114: ("Limite de 30 ms", echeance(30)),
        115: ("Meilleur modèle à 3 Wh au plus", [choix_energie(3)]),
        116: ("Omission à deux unités", decision(cout=2)),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page", nargs="?", type=int, choices=range(95, 117))
    choix = parser.parse_args().page
    for page, fonction in enumerate(EXPERIENCES, 95):
        if choix is None or choix == page:
            valeurs = [round(x, 5) for x in fonction()]
            print(page, fonction.__name__)
            for etiquette, valeur in zip(LEGENDES[page], valeurs):
                print(f"  {etiquette} : {valeur:g}")
            description, valeurs = variantes()[page]
            print("  Exercice —", description, ":", ", ".join(f"{v:.6g}" if isinstance(v, (int, float)) else v for v in valeurs))
