"""Recalculs distincts des notebooks des parties XIII et XIV, sur l’édition locale."""

import hashlib
from itertools import product
import json
from math import ceil, log, sqrt
from pathlib import Path
from statistics import mean

import pymupdf as pdf
import sympy as sp

LIVRES = Path(__file__).resolve().parents[1] / "livres"


def verifier_modele(pages):
    x = sp.Matrix([[1, 1], [2, 1], [3, 1]])
    for depart, delais in [(194, [11, 16, 15]), (230, [4, 9, 8])]:
        y = sp.Matrix(delais)
        droite = x.solve_least_squares(y)
        residu = y - x * droite
        assert residu.dot(residu) == 6 and x.T * residu == sp.zeros(2, 1)
        assert tuple(residu) == (-1, 2, -1) and "(-1, 2, -1)" in pages[depart]
        if depart == 230:
            pointe = sp.Matrix([[4, 1], [5, 1]]) * droite
            assert list(pointe) == [11, 13]
            erreurs = [
                mean(abs(v - u) for u, v in zip(prev, [18, 24]))
                for prev in (pointe, [mean(delais)] * 2)
            ]
            assert erreurs == [9, 14] and all(
                f"{e} ms" in pages[depart] for e in erreurs
            )
    a = sp.diag(1, sp.Rational(1, 100))
    assert a.condition_number() == 100 and "vaut 100" in pages[197]
    z = sp.Symbol("z", real=True)
    perte = 3 * sp.log(1 + sp.exp(z)) - 2 * z
    assert sp.solve(perte.diff(z), z) == [sp.log(2)] and "b = ln 2" in pages[193]


def verifier_derivation(pages):
    u, v, t = sp.symbols("u v t")
    perte = ((u + 2 * v - 4) ** 2 + (u * v) ** 2) / 2
    gradient = tuple(perte.diff(x).subs({u: 2, v: 3}) for x in (u, v))
    assert gradient == (22, 20) and str(gradient) in pages[200]
    # Dériver deux polynômes à une variable sans construire la hessienne.
    coupes = [perte.subs({u: 1 + t, v: 2 + s * t}) for s in [1, -1]]
    valeurs = [c.diff(t, 2).subs(t, 0) for c in coupes]
    assert valeurs == [22, -2] and "22 et -2" in pages[201]
    cout = (u * u + 2 * v * v) / 2
    lagrangien = cout + t * (1 - u - v)
    point = sp.solve([lagrangien.diff(x) for x in (u, v, t)], (u, v, t), dict=True)[0]
    assert cout.subs(point) == sp.Rational(1, 3)
    assert point[t] == sp.Rational(2, 3) and "2/3" in pages[204]
    # Deux contraintes saturées et même multiplicateur sur les deux supports.
    svm = u * u / 2 + t * (1 + u + v) + t * (1 - 9 * u - v)
    borne = svm.subs(u, sp.solve(svm.diff(u), u)[0])
    optimum = sp.solve(borne.diff(t), t)[0]
    assert borne.subs(t, optimum) == optimum == sp.Rational(1, 32)
    assert "1/32" in pages[205]


def verifier_probabilites(pages):
    p = sp.Symbol("p")
    for a_priori, attendu in [(1, 5), (2 * (1 - p), 6)]:
        poids = a_priori * (1 - p) ** 3
        valeur = sp.integrate(p * poids, (p, 0, 1)) / sp.integrate(poids, (p, 0, 1))
        assert valeur == sp.Rational(1, attendu)
    assert "1/6" in pages[208]
    assert (
        mean((a - b) ** 2 for a, b in product([10, 12], [8, 12])) == 6
        and "6 ms²" in pages[211]
    )
    for m in [1, 20]:
        seuil = f"{100 * (1 - (0.05 / m) ** 0.01):.2f}".replace(".", ",")
        assert seuil + " %" in pages[213]
    for p in [0.9, 0.75]:
        perte = -(3 * log(p) + log(1 - p)) / 4
        assert f"{perte:.3f}".replace(".", ",") in pages[214]


def verifier_defis(pages):
    # Le produit de deux carrés donne l’identité des moyennes.
    a, b = sp.symbols("a b", positive=True)
    m, g, h = (a * a + b * b) / 2, a * b, 2 * a * a * b * b / (a * a + b * b)
    assert sp.simplify(m - g - (a - b) ** 2 / 2) == 0 and sp.simplify(m * h - g**2) == 0
    assert sqrt(0.9 * 0.1) < 0.4 < (0.9 + 0.1) / 2 and "0,18" in pages[232]
    # Le dernier bit et la parité s'accordent sur les exemples, mais divergent sur 010.
    mots = list(product((0, 1), repeat=3))
    exemples = [(0, 0), (1, 1)]

    def accord(table, observations):
        return all(table[i] == classe for i, classe in observations)

    lectures = [tuple(mot[j] for mot in mots) for j in range(3)]
    dernier = lectures[-1]
    parite = tuple(sum(mot) % 2 for mot in mots)
    assert [t for t in lectures if accord(t, exemples)] == [dernier]
    assert accord(parite, exemples) and (dernier[2], parite[2]) == (0, 1)
    conflit = exemples + [(2, 0), (2, 1)]
    assert not any(accord(t, conflit) for t in product((0, 1), repeat=8))
    assert all("biais inductif" in pages[n] for n in (213, 232))
    assert "aucune règle déterministe" in pages[232]

    # Balayer toutes les tables avec les deux exemples imposés.
    for n, attendu in [(3, 4), (4, 64)]:
        taille = 2**n

        def compatible(table):
            return all(c != table[taille - 1 - i] for i, c in enumerate(table))

        nombre = sum(
            compatible((0, 1, *suite)) for suite in product((0, 1), repeat=taille - 2)
        )
        assert nombre == attendu
        parite = [i.bit_count() % 2 for i in range(taille)]
        assert compatible(parite) == bool(n % 2)
        assert ("quatre règles" if n == 3 else "64 règles") in pages[232]
        print(n, "bits,", nombre, "règles compatibles")


def verifier_relais(pages):
    def matrice(n):
        return sp.Matrix(
            n, n, lambda i, j: sp.Rational(1, 2) if (i - j) % n in (1, n - 1) else 0
        )

    p, q = matrice(5), matrice(4)
    assert p == p.T and p * sp.ones(5, 1) == sp.ones(5, 1)
    assert 4 * p**2 + 2 * p - sp.eye(5) == sp.ones(5)
    assert p.eigenvals() == {1: 1, (-1 + sp.sqrt(5)) / 4: 2, (-1 - sp.sqrt(5)) / 4: 2}
    x = sp.Matrix([0, 4, 0, 4])
    assert q * x != x and q**2 * x == x
    assert (sp.eye(4) + q) * x / 2 == sp.ones(4, 1) * 2
    y = sp.Matrix([*x, 2])
    assert list(p * y) == [3, 0, 4, 1, 2]
    assert list(2 * p**2 * y) == [2, 7, 1, 6, 4]
    # Pour deux lignes, le poids commun est la somme des minima colonne par colonne.
    lignes = (p**2).tolist()
    assert min(sum(map(min, a, b)) for a in lignes for b in lignes) >= sp.Rational(1, 4)
    assert 4 * sp.Rational(3, 4) ** 50 < sp.Rational(3, 1000000)
    assert max(abs(v - 2) for v in p**18 * y) > sp.Rational(1, 20)
    assert max(abs(v - 2) for v in p**19 * y) < sp.Rational(1, 20)
    assert "centième tour" in pages[233] and "surlissage" in pages[234]
    assert "tour 19" in pages[234]
    print("Deux anneaux, spectre, contraction et borne au tour 100 vérifiés")


def verifier_afficheur(doc, pages):
    from xml.etree import ElementTree

    nom = "dix_chiffres_sur_sept_segments_fr.svg"
    dessin = ElementTree.fromstring(doc.embfile_get(nom))
    chiffres = dessin.findall("{*}g/{*}g")
    assert len(chiffres) == 10
    messages = []
    for i, chiffre in enumerate(chiffres):
        assert str(i) == chiffre.findtext("{*}text")
        actifs = {
            barre.attrib["d"]
            for barre in chiffre.findall("{*}path")
            if int(barre.attrib["stroke-width"]) > 2
        }
        h = sum(" H" in barre for barre in actifs)
        messages.append(
            (h, len(actifs) - h, "M0 54 V90" in actifs, "M0 6 V42" in actifs)
        )
    assert [len({m[:k] for m in messages}) for k in (2, 3, 4)] == [7, 9, 10]
    frequences = [10, 10, 20, 5, 10, 5, 10, 10, 10, 10]
    groupes = {m[:2] for m in messages}
    assert (
        sum(
            max(f for m, f in zip(messages, frequences, strict=True) if m[:2] == g)
            for g in groupes
        )
        == 80
    )
    assert "sept segments" in pages[235] and all(
        s in pages[236] for s in ("70 %", "90 %", "80 points sur 100")
    )
    print("Sept, neuf puis dix messages distincts vérifiés sur le dessin joint au PDF")


def verifier_defis_appliques(pages):
    """Refaire les calculs des défis 5 à 20 sans charger le code des ateliers."""

    def verifier(n, fragment):
        assert fragment in pages[n], (n, fragment)

    # Bac et MPI. Utiliser une chaîne à deux états puis énumérer les coupures.
    q = sp.Rational
    transition = sp.Matrix([[94, 35], [6, 65]]) / 100
    depart = sp.Matrix([96, 4]) / 100
    fixe = sp.Matrix([35, 6]) / 41
    assert transition * fixe == fixe and (transition * depart)[0] == q(9164, 10000)
    verifier(238, "85,37 %")
    delais = (1, 2, 6, 7, 13, 14)

    def dispersion(xs):
        return sum(x * x for x in xs) - q(sum(xs) ** 2, len(xs))

    couts = [dispersion(delais[:i]) + dispersion(delais[i:]) for i in range(1, 6)]
    assert couts == [q(506, 5), q(101, 2), q(128, 3), q(53, 2), q(454, 5)]
    verifier(240, "26,5")
    # CentraleSupélec. Spectre exact et coût du tournoi.
    cov = (sp.eye(12) + 4 * sp.ones(12)) / 5
    assert cov.eigenvals() == {q(49, 5): 1, q(1, 5): 11}
    assert max(cov.eigenvals()) / cov.trace() == q(49, 60)
    verifier(242, "81,7 %")
    distances = dict(zip("ABCDEFGH", (34, 11, 65, 17, 28, 56, 41, 23), strict=True))
    ordre = sorted(distances, key=distances.get)
    assert "".join(ordre[:3]) == "BDH"
    adversaires = ["A", min("CD", key=distances.get), min("EFGH", key=distances.get)]
    assert min(adversaires, key=distances.get) == ordre[1]
    assert len(distances) - 1 + len(adversaires) - 1 == 9
    verifier(244, "1 032")
    # Ridge, duplication et garantie de généralisation.
    a = sp.Matrix([[10, 6, 8]])
    beta = a.pinv() * sp.Matrix([10])
    assert beta == sp.Matrix([q(1, 2), q(3, 10), q(4, 10)]) and beta.dot(beta) == q(
        1, 2
    )
    assert [mean(((x + d) / 2 - x) ** 2 for d in (-1, 1)) for x in (1, 3)] == [0.5, 2.5]
    verifier(246, "2,5")
    b = sp.Symbol("b", real=True)
    optima = [sp.solve(sp.diff((3 - b) ** 2 + b * b / k, b), b)[0] for k in (1, 2)]
    assert optima == [q(3, 2), 2] and sum(map(abs, (q(1, 4), q(3, 4)))) == 1
    verifier(248, "1,5 puis 2")
    m = ceil(log(12 / 0.025) / (2 * 0.025**2))
    assert m == 4940 and 1 / 64 + 0.025 < 0.05
    verifier(250, "4 940")
    # Signal gaussien, reconstruction de chiffres et agrégation des gradients.
    for k, estimation, variance in [
        (1, q(8, 5), q(1, 5)),
        (q(1, 2), q(4, 5), q(4, 5)),
        (0, 0, 1),
    ]:
        risque = 1 - 2 * k * b + q(5, 4) * b**2
        pente = sp.solve(sp.diff(risque, b), b)[0]
        assert 2 * pente == estimation and risque.subs(b, pente) == variance
    verifier(252, "variance de 0,8")
    erreurs = [
        mean((1 - x) ** 2 for x in sortie) for sortie in [[1] * 6 + [0.49], [0.75] * 7]
    ]
    assert round(erreurs[1] - erreurs[0], 5) == 0.02534 and 0.49 < 0.5 <= 0.75
    verifier(254, "0,02534")
    perte = ((b - 4) ** 2 + 3 * (b + 2) ** 2) / 8
    gradient = sp.diff(perte, b).subs(b, 0)
    assert gradient == q(1, 2)
    assert perte.subs(b, -gradient / 5) == q(3455, 1000) < perte.subs(b, 0)
    assert perte.subs(b, q(1, 5)) == q(362, 100) > perte.subs(b, 0)
    verifier(256, "3,455")
    # Sélection de variables avec et sans accès aux quatre réponses cachées.
    colonnes = list(product((0, 1), repeat=8))
    compatibles = [v for v in colonnes if v[:4] == (1, 0, 0, 1)]
    assert len(compatibles) == 16 and mean(sum(v[4:]) for v in compatibles) == 2
    verifier(258, "256 colonnes")
    variances = {n: q(64, 25) * (q(1, n) + q(1, 20 - n)) for n in range(1, 20)}
    assert min(variances, key=variances.get) == 10 and variances[10] == q(64, 125)
    loi = b**2 * (1 - b) ** 8
    posterior = sp.integrate(b * loi, (b, 0, 1)) / sp.integrate(loi, (b, 0, 1))
    assert 10 + 30 * posterior == q(35, 2)
    verifier(260, "17,5 ms")
    # Sélection par pivot et alertes rares.
    droite = [v for v in ordre if distances[v] > distances["E"]]
    assert ordre[5] == droite[1] == "G" and sum(range(1, 8)) == 28
    verifier(262, "28 comparaisons")
    assert round(sqrt(2) * 0.2, 3) == 0.283
    assert round(100 * 90 / (90 + 999900 * 0.001), 2) == 8.26
    verifier(264, "8,26 %")
    # Dés et TPE. Énumérer d'abord sans filtrer, puis conditionner sur six 1.
    sommes = [sum(pair) for pair in product(range(1, 7), repeat=2)]
    assert (sommes.count(7), sommes.count(8)) == (6, 5)
    verifier(266, "36 couples")
    suites = list(product((0, 1), repeat=12))
    signaux = [s for s in suites if sum(s[i] != s[i + 1] for i in range(11)) >= 10]
    assert (len(signaux), len(suites)) == (24, 4096)
    assert [sum(sum(s) == 6 for s in lot) for lot in (signaux, suites)] == [12, 924]
    verifier(268, "0,586 %")
    verifier(268, "12 fois sur 924")
    print("Défis 5 à 20 vérifiés, dont les 4 096 suites du TPE")


def verifier_questions_et_distances(pages):
    # Reconstituer les quatre règles sans supposer la table du notebook.
    regles = [
        s
        for s in product((0, 1), repeat=8)
        if s[:2] == (0, 1) and all(s[k] + s[7 - k] == 1 for k in range(4))
    ]
    assert len(regles) == 4 and len({(s[2], s[5]) for s in regles}) == 2
    assert len({(s[2], s[3]) for s in regles}) == 4 and "64 règles" in pages[270]
    q = sp.Rational(4072, 4096)
    assert q**509 > sp.Rational(1, 20) >= q**510
    assert round(float(q**30) * 100) == 84 and "510 suites" in pages[272]
    assert round(100 * (1 - 0.05 ** (1 / 30)), 2) == 9.5
    # Toutes les politiques constantes par groupe, vérification parfaite puis imparfaite.
    for cout, minimum in [(1, 15), (1.5, 17.5)]:
        pertes = [
            sum(
                (t * cout if verif else 5 * err)
                for verif, t, err in zip(choix, (10, 5, 5), (1, 1, 3), strict=True)
            )
            for choix in product((0, 1), repeat=3)
        ]
        assert min(pertes) == minimum
    assert "17,5 points" in pages[274]
    x = sp.Symbol("x")
    g = x + x * (x - 1) * (x - 2)
    assert [g.subs(x, i) for i in range(4)] == [0, 1, 2, 9]
    assert "convexe" in pages[276] and "10 %" in pages[276]
    assert 0.25**2 == 0.5**4 and (0.25 * 0.5**3) ** (-0.25) < 4
    assert "1,25 bit" in pages[278] and "2,38" in pages[278]

    # Intégrer la distance entre les deux fonctions de répartition par intervalles.
    def w1(a, b):
        bornes = sorted(set(a + b))
        return sum(
            (y - x) * abs(mean(t <= x for t in a) - mean(t <= x for t in b))
            for x, y in zip(bornes, bornes[1:])
        )

    assert w1([10, 40], [11, 50]) == 5.5 and w1([10, 40], [25, 25]) == 15
    assert "5,5 ms" in pages[280] and "15 ms" in pages[280]
    print("Défis 21 à 26 vérifiés indépendamment")


def verifier_consultation(doc):
    # Comparer les citations intégrées au texte du PDF sans exécuter son code.
    import ast

    notebook = json.loads(doc.embfile_get("tp_consultation_du_guide_par_rag_fr.ipynb"))
    code = ast.parse("".join(notebook["cells"][1]["source"]))
    fiches = next(
        ast.literal_eval(a.value)
        for a in code.body
        if isinstance(a, ast.Assign)
        and isinstance(a.targets[0], ast.Name)
        and a.targets[0].id == "fiches"
    )
    assert set(fiches) == {173, 192, 193, 194}
    for page, (_, phrase) in fiches.items():
        assert phrase.replace("’", "'") in " ".join(doc[page - 1].get_text().split())
    print(len(fiches), "passages du notebook de consultation retrouvés dans le guide")


def main():
    inventaire = json.loads(
        (LIVRES / "les_grandes_idees_des_reseaux_publication_fr.json").read_text(
            encoding="utf-8"
        )
    )
    fiche = next(
        b for b in inventaire["books"] if "demonstrations_et_consultation" in b
    )
    contenu = (LIVRES / fiche["pdf"]).read_bytes()
    assert hashlib.sha256(contenu).hexdigest() == fiche["sha256"]
    with pdf.open(stream=contenu, filetype="pdf") as doc:
        pages = {n: " ".join(doc[n - 1].get_text().split()) for n in range(191, 281)}
        verifier_modele(pages)
        verifier_derivation(pages)
        verifier_probabilites(pages)
        verifier_defis(pages)
        verifier_relais(pages)
        verifier_afficheur(doc, pages)
        verifier_defis_appliques(pages)
        verifier_questions_et_distances(pages)
        verifier_consultation(doc)
    print("Calculs vérifiés pour l’édition", fiche["edition"], fiche["sha256"])


if __name__ == "__main__":
    main()
