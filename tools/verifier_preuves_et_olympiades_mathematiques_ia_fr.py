"""Recalculs distincts des notebooks des parties XIII et XIV, sur l’édition locale."""

import hashlib
from itertools import product
import json
from math import log, sqrt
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
        pages = {n: " ".join(doc[n - 1].get_text().split()) for n in range(191, 233)}
        verifier_modele(pages)
        verifier_derivation(pages)
        verifier_probabilites(pages)
        verifier_defis(pages)
        verifier_consultation(doc)
    print("Calculs vérifiés pour l’édition", fiche["edition"], fiche["sha256"])


if __name__ == "__main__":
    main()
