"""Rejouer l'édition 1.27 depuis les PDF publics de référence (PyMuPDF 1.26.7)."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import pymupdf as pdf

if __package__:
    from . import transformers_inference_fr as tr
    from . import banque_agilab_mathematiques_ia_fr as parcours
else:
    import transformers_inference_fr as tr
    import banque_agilab_mathematiques_ia_fr as parcours

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "livres"
BASE = "549c4360831b0a418ff6034a90c347b3f0267913"
MANIFEST = BOOKS / "les_grandes_idees_des_reseaux_publication_fr.json"
DATA = "https://github.com/Emmimal/correlation-blind/blob/main/results/tables/summary_by_dataset.csv"
PAPER = "https://proceedings.mlr.press/v70/guo17a/guo17a.pdf"
WEB = "https://github.com/jpmorard/les-grandes-idees-des-reseaux/blob/main/livres/"
INK, TEAL, PALE = (0.08, 0.19, 0.30), (0.00, 0.37, 0.40), (0.92, 0.96, 0.96)
PARTS = [
    (
        3,
        29,
        "I   Lire les mathématiques",
        "Des quatre opérations au calcul d’une pente et à la lecture d’une matrice.",
    ),
    (
        30,
        56,
        "II   Comprendre les modèles",
        "Avec les sommes et les vecteurs, déchiffrez une équation d’article p. 52.",
    ),
    (
        57,
        68,
        "III   Consolider ses acquis",
        "Après un premier essai, vérifiez vos calculs p. 61 à 65. Lexique p. 57.",
    ),
    (
        69,
        94,
        "IV   Explorer les données",
        "À partir de la covariance p. 39, expliquez les 32,63 points d’écart p. 72.",
    ),
    (
        95,
        116,
        "V   Décider dans l’incertitude",
        "Avec les probabilités p. 30, choisissez comment tester une décision.",
    ),
    (
        117,
        160,
        "VI   Construire et évaluer une IA",
        "Reprenez le gradient p. 14, entraînez un neurone et critiquez un résultat.",
    ),
    (
        161,
        180,
        tr.TITLE,
        "Calculer une attention, réutiliser les clés et valeurs, puis estimer le coût.",
    ),
]
LABS = [
    (76, 82, "de_la_donnee_a_la_decision_pieges_de_la_science_des_donnees_fr.py"),
    (83, 94, "comprendre_les_statistiques_par_experimentation_fr.py"),
    (95, 116, "science_des_donnees_et_decisions_reseau_fr.py"),
    (117, 124, "tp_neurone_et_apprentissage_fr.ipynb"),
    (125, 132, "tp_raisonnement_et_verification_fr.ipynb"),
    (133, 138, "tp_audit_des_reponses_ia_fr.ipynb"),
    (139, 144, "tp_cout_du_calcul_ia_fr.ipynb"),
    (145, 150, "tp_autoevaluation_ia_fr.ipynb"),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def base(path):
    return subprocess.check_output(
        ["git", "show", f"{BASE}:{path.relative_to(ROOT)}"], cwd=ROOT
    )


def line(p, x, y, s, size=11, bold=False, color=INK, target=None):
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    font = "hebo" if bold else "helv"
    end = x + pdf.get_text_length(s, fontname=font, fontsize=size)
    assert end < 541, (s, end)
    p.insert_text(
        (x, y), s, fontname=font, fontsize=size, color=TEAL if target else color
    )
    if target:
        dest = (
            dict(kind=pdf.LINK_GOTO, page=target - 1, to=pdf.Point(0, 0))
            if isinstance(target, int)
            else dict(kind=pdf.LINK_URI, uri=target)
        )
        p.insert_link(dict(dest, **{"from": pdf.Rect(x - 1, y - size, end + 1, y + 3)}))
    return end


def erase(p, rect):
    p.add_redact_annot(rect, fill=False)
    p.apply_redactions(images=0, graphics=0)


def replace(p, old, new, target=None, size=10.5):
    (r,) = p.search_for(old)
    erase(p, r + (1, 2, -1, -2))
    line(p, r.x0, r.y1 - 2, new, size, target=target)


def plan(p):
    for q in p.get_links():
        p.delete_link(q)
    erase(p, (30, 46, 560, 790))
    p.draw_rect((30, 46, 560, 790), color=None, fill=(1, 1, 1))
    line(p, 60, 78, "Quel chemin prendre ?", 23, True)
    line(
        p,
        60,
        104,
        "Choisissez votre objectif. Les titres en vert ouvrent la partie correspondante.",
    )
    for i, (start, end, title, detail) in enumerate(PARTS):
        y = 132 + i * 49
        line(p, 60, y, title, 14, True, target=start)
        line(p, 460, y, f"p. {start} à {end}", 10, True, target=start)
        line(p, 60, y + 19, detail, 10.8)
    line(p, 60, 498, "Trois parcours à votre rythme", 16, True)
    for i, (name, detail, dest) in enumerate(
        [
            (
                "Reprendre les bases",
                "I, II et III. Commencez par lire 2x comme 2 fois x.",
                3,
            ),
            (
                "Analyser des données",
                "I, II, IV et V. Comparez deux nuages de points.",
                69,
            ),
            (
                "Lire un article d’IA",
                "II, IV, V, VI et VII. Revoyez les pages 6, 9 et 42 avant la 44.",
                44,
            ),
        ]
    ):
        y = 530 + i * 28
        line(p, 60, y, name, 11, True, target=dest)
        line(p, 204, y, detail, 10.7)
    line(p, 60, 630, "Avant de commencer", 15, True)
    line(
        p,
        60,
        655,
        "Calculez 3 au carré, puis la moyenne de 2 et 6. Si un coût augmente avec un réglage,",
    )
    line(
        p,
        60,
        672,
        "dans quel sens le modifier un peu ? Vous trouvez 9 et 4, puis vous réduisez le réglage.",
    )
    line(
        p,
        60,
        696,
        "Pour chaque formule, nommez les entrées, la sortie et les hypothèses. Cachez le corrigé,",
    )
    line(
        p,
        60,
        713,
        "puis refaites le calcul avec d’autres nombres. Les 21 étapes se terminent page 56.",
    )
    line(
        p,
        60,
        744,
        "Vidéo de Céline De Luca sur l’apprentissage",
        10,
        True,
        target="https://www.youtube.com/watch?v=ZkvyauNjBHM",
    )
    for x, label, n in [
        (60, "Collection · 58", 58),
        (165, "Réponses · 61", 61),
        (270, "Ateliers · 68", 68),
        (380, "Épreuve de lecture · 151", 151),
    ]:
        line(p, x, 772, label, 10, True, target=n)


def workshops(p):
    line(p, 65, 557, "Du calcul sur papier à l’expérience", 16, True)
    line(
        p,
        65,
        580,
        "Choisissez un atelier. Notez votre prédiction, puis ouvrez le code en pied de page.",
        10.7,
    )
    rows = [
        (
            "76   Repérer les biais",
            "Revoir les moyennes p. 70. Tester une sélection.",
            76,
        ),
        (
            "83   Simuler des mesures",
            "À partir du cas p. 72, comparer les graphes p. 88.",
            83,
        ),
        ("95   Décider", "Revoir le seuil p. 75. Chercher un effet de groupe.", 95),
        ("117   Construire", "Reprendre le gradient p. 14. Ajuster un poids.", 117),
        ("125   Raisonner", "Après le neurone, décomposer une réponse.", 125),
        ("133   Vérifier", "Revoir les hypothèses p. 50. Chercher une objection.", 133),
        (
            "139   Mesurer le coût",
            "Revoir les unités p. 5. Estimer avant de mesurer.",
            139,
        ),
        (
            "145   Se tester",
            "Après les ateliers, défendre une décision sans aide.",
            145,
        ),
        (
            "151   Lire un article",
            "Revoir la confiance p. 34. Interpréter une figure.",
            151,
        ),
    ]
    rows.append(
        ("153   Projet autonome", "Choisir un modèle et le tester sur une année.", 153)
    )
    for i, (title, goal, n) in enumerate(rows):
        line(p, 65, 603 + 18.5 * i, title, 10.5, True, target=n)
        line(p, 221, 603 + 18.5 * i, goal, 10.3)


def exam(d):
    for _ in range(2):
        d.new_page(width=d[0].rect.width, height=d[0].rect.height)
    for n, title in [
        (151, "Peut-on se fier à une confiance de 90 % ?"),
        (152, "Corrigé et barème de lecture"),
    ]:
        p = d[n - 1]
        line(
            p,
            60,
            44,
            "VI   /   LECTURE SCIENTIFIQUE                                      AUTOÉVALUATION   /   10",
            10,
            True,
            TEAL,
        )
        line(p, 60, 89, title, 21, True)
        line(p, 60, 809, "Lire les mathématiques de l’IA", 8)
        line(p, 520, 809, str(n), 8)
        line(
            p,
            60,
            770,
            "Guo, Pleiss, Sun et Weinberger (2017) · On Calibration of Modern Neural Networks",
            10,
            True,
            target=PAPER,
        )
        if n == 151:
            line(
                p,
                60,
                124,
                "Ouvrez l’article en bas de page. Lisez la figure 1 et l’équation (3). Le cas ci-dessous",
            )
            line(
                p,
                60,
                141,
                "permet de travailler hors ligne. Ses valeurs fictives diffèrent de celles de l’article.",
            )
            line(p, 60, 178, "Une alerte de congestion", 15, True)
            line(
                p,
                60,
                202,
                "Un modèle choisit entre deux classes. Pour chaque décision, il affiche la probabilité",
            )
            line(
                p,
                60,
                219,
                "de la classe choisie. On regroupe cent décisions selon cette confiance annoncée.",
            )
            line(p, 60, 252, "Groupe", 10, True)
            line(p, 175, 252, "Confiance et réussite observée", 10, True)
            for i, (label, a, b) in enumerate(
                [("A   80 décisions", 60, 65), ("B   20 décisions", 90, 70)]
            ):
                y = 287 + i * 60
                line(p, 60, y + 7, label, 11, True)
                for j, v in enumerate([a, b]):
                    yy = y - 12 + 18 * j
                    p.draw_rect(
                        (175, yy, 175 + v * 3, yy + 11),
                        color=None,
                        fill=INK if j == 0 else TEAL,
                    )
                    line(p, 183 + v * 3, yy + 9, f"{v} %", 10, True)
            line(
                p,
                60,
                389,
                "Dans chaque paire, la barre du haut indique la confiance, celle du bas la réussite.",
                10,
            )
            p.draw_rect((60, 410, 535, 482), color=None, fill=PALE)
            line(
                p,
                73,
                434,
                "Erreur de calibration attendue (ECE), équation (3) réécrite pour deux groupes",
                11,
                True,
            )
            line(
                p,
                73,
                462,
                "ECE = (|A| / n) × |acc(A) - conf(A)| + (|B| / n) × |acc(B) - conf(B)|",
                13,
                True,
            )
            line(p, 60, 514, "Rédigez cinq réponses avant de tourner la page", 15, True)
            for i, s in enumerate(
                [
                    "1   Que désignent n, |A|, acc et conf ? Quel autre rôle jouent les barres verticales ?",
                    "2   Combien de décisions sont correctes ? Calculez ensuite l’ECE en points.",
                    "3   Pourquoi chaque décision doit-elle appartenir à un seul groupe ?",
                    "4   Dans quel groupe le modèle est-il trop sûr de lui ? Reliez ce signe à la figure 1.",
                    "5   Fusionnez A et B. Que masque le résultat ? Proposez une vérification sur un autre site.",
                ]
            ):
                line(p, 60, 548 + i * 32, s, 10.8)
            line(p, 60, 723, "Relire la confiance · p. 34", 11, True, target=34)
            line(p, 352, 723, "Comparer au corrigé · p. 152", 11, True, target=152)
        else:
            line(
                p,
                60,
                125,
                "Accordez un point par élément justifié dans chaque paire. Ce bilan de lecture sur dix",
            )
            line(
                p,
                60,
                143,
                "reste distinct du bilan pratique de la page 150. Conservez votre première réponse.",
            )
            for i, (h, a, b, c) in enumerate(
                [
                    (
                        "1   Traduire les symboles",
                        "Un point pour n = 100 et |A| = 80. Ici, les barres comptent des observations.",
                        "Un point pour les deux taux. acc mesure la réussite et conf la confiance moyenne.",
                        "Autour de leur différence, les barres donnent la valeur absolue.",
                    ),
                    (
                        "2   Retrouver les nombres",
                        "Un point pour 80 × 0,65 + 20 × 0,70 = 52 + 14 = 66 décisions correctes.",
                        "Un point pour 0,8 × 5 + 0,2 × 20 = 8 points d’erreur de calibration.",
                        "Le taux d’erreur de classification, lui, vaut 34 %.",
                    ),
                    (
                        "3   Lire les conditions du calcul",
                        "Un point pour une partition complète, sans double compte. Chaque observation",
                        "doit peser une fois. Un point pour expliquer que les poids totalisent alors 1.",
                        "Avec un groupe vide, on omet le terme pour éviter une division par zéro.",
                    ),
                    (
                        "4   Interpréter la figure",
                        "Un point pour B. Sur 20 décisions, le modèle en suggère 18 correctes et en réussit 14.",
                        "Un point pour le lien avec la figure 1. Dans un diagramme de fiabilité, une réussite",
                        "inférieure à la confiance place le résultat sous la diagonale. A montre le cas inverse.",
                    ),
                    (
                        "5   Critiquer et vérifier",
                        "Un point pour le piège. La confiance globale vaut 0,8 × 60 + 0,2 × 90 = 66 %.",
                        "Après fusion, l’ECE tombe à zéro car les écarts se compensent. Un point pour un test",
                        "sur un site indépendant avec les mêmes intervalles, les effectifs et les écarts signés.",
                    ),
                ]
            ):
                y = 189 + 100 * i
                line(p, 60, y, h, 14, True, color=TEAL)
                for j, s in enumerate([a, b, c]):
                    line(p, 60, y + 21 + j * 16, s, 10.7)
            line(
                p,
                60,
                688,
                "À refaire. Inversez les effectifs et gardez les taux. Retrouvez 17 points d’écart.",
                11,
                True,
            )
            line(p, 60, 717, "Énoncé · 151", 11, True, target=151)
            line(p, 200, 717, "Pondération · 147", 11, True, target=147)
            line(p, 374, 717, "Probabilités · 93", 11, True, target=93)


FIGURES = [
    (5, 505, "temps_transmission_debit_fr.svg"),
    (9, 551, "normes_vecteur_triangle_fr.svg"),
    (11, 551, "pente_secante_tangente_fr.svg"),
    (14, 576, "gradient_direction_pas_fr.svg"),
    (29, 475, "compteur_modulo_huit_fr.svg"),
    (30, 564, "probabilites_conditionnelles_alarmes_fr.svg"),
    (32, 565, "esperance_equilibre_pondere_fr.svg"),
    (43, 566, "minimum_sous_contrainte_fr.svg"),
    (47, 563, "markov_alternance_periodique_fr.svg"),
    (49, 634, "retropropagation_erreur_fr.svg"),
    (96, 651, "pearson_dependance_alarme_fr.svg"),
    (109, 618, "prevision_debit_references_fr.svg"),
    (114, 618, "rang_centile_delai_fr.svg"),
    (118, 591, "relu_valeur_absolue_fr.svg"),
    (123, 615, "xor_quatre_couples_fr.svg"),
    (141, 633, "cache_cles_valeurs_requetes_fr.svg"),
]


def insert_figures(d):
    """Conserver les tracés vectoriels et le SVG éditable dans le guide."""
    for number, top, name in FIGURES:
        raw = (BOOKS / name).read_bytes()
        page = d[number - 1]
        with pdf.open(stream=raw, filetype="svg") as svg:
            data = svg.convert_to_pdf()
        with pdf.open(stream=data, filetype="pdf") as vector:
            bounds = vector[0].rect
            assert not vector[0].get_images() and vector[0].get_drawings()
            area = pdf.Rect(60, top, 535, top + 475 * bounds.height / bounds.width)
            assert not any(
                area.intersects(pdf.Rect(b[:4])) for b in page.get_text("blocks")
            ), name
            assert not any(
                area.intersects(link["from"]) for link in page.get_links()
            ), name
            page.show_pdf_page(area, vector, 0)
        xref = d.embfile_add(name, raw, desc=f"Figure de la page {number}")
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(xref, "Params/" + key, "(D:20261215)")


PROJECT = "projet_validation_et_lecture_scientifique_fr.md"
RESOURCES = [
    "validation_temporelle_mauna_loa_fr.py",
    "co2_mensuel_mauna_loa_2016_2021.csv",
]
PROJECT_SVG = [
    "surapprentissage_capteur_fr.svg",
    "validation_temporelle_co2_fr.svg",
    "scores_validation_mauna_loa_fr.svg",
]


def project(d):
    pages = (BOOKS / PROJECT).read_text().strip().split("\n\n# ")
    assert len(pages) == 8
    for _ in pages:
        d.new_page(width=d[0].rect.width, height=d[0].rect.height)
    for name in RESOURCES + PROJECT_SVG:
        xref = d.embfile_add(
            name,
            (BOOKS / name).read_bytes(),
            desc="Projet de validation et de lecture scientifique",
        )
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(xref, "Params/" + key, "(D:20261215)")
    outline = [[2, "Projet autonome et corrigés", 153]]
    for n, chunk in enumerate(pages, 153):
        p = d[n - 1]
        title, *body = chunk.removeprefix("# ").splitlines()
        outline.append([3, title, n])
        line(
            p,
            60,
            44,
            "VI   /   PROJET AUTONOME" if n < 157 else "VI   /   CORRIGÉS DU PROJET",
            10,
            True,
            TEAL,
        )
        line(p, 60, 81, title, 20, True)
        y = 114
        for row in body:
            if row.startswith("## "):
                line(p, 60, y + 7, row[3:], 13, True, TEAL)
                y += 30
            elif row.startswith("!["):
                name = row.split("](")[1][:-1]
                assert name in PROJECT_SVG
                with pdf.open(BOOKS / name) as doc:
                    with pdf.open(stream=doc.convert_to_pdf(), filetype="pdf") as svg:
                        height = 475 * svg[0].rect.height / svg[0].rect.width
                        p.show_pdf_page(
                            pdf.Rect(60, y - 6, 535, y - 6 + height), svg, 0
                        )
                        y += height + 15
            elif row.startswith("["):
                label, url = row.split("](")
                line(p, 60, 759, label[1:], 10, True, target=url[:-1])
            elif " · p. " in row:
                line(p, 60, 759, row, 10, True, target=int(row.split(" · p. ")[1]))
            elif row.startswith("> "):
                p.draw_rect((60, y - 13, 535, y + 8), color=None, fill=PALE)
                line(p, 70, y + 1, row[2:], 11, True)
                y += 28
            else:
                current = ""
                for word in row.split():
                    candidate = (current + " " + word).strip()
                    if pdf.get_text_length(candidate, fontsize=11) > 473:
                        line(p, 60, y, current)
                        y += 15
                        current = word
                    else:
                        current = candidate
                line(p, 60, y, current)
                y += 23
        assert y < 752, (n, y)
        line(p, 60, 809, "Lire les mathématiques de l'IA", 8)
        line(p, 520, 809, str(n), 8)
    return outline


def guide(d):
    for lo, hi, name in LABS:
        content = base(BOOKS / name)
        xref = d.embfile_add(name, content, desc=f"Pages {lo} à {hi}")
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(xref, "Params/" + key, "(D:20261215)")
    insert_figures(d)
    toc = d.get_toc()
    exam(d)
    more = project(d)
    more += tr.render(d, BOOKS, line, WEB)
    erase(d[39], (64, 712, 530, 757))
    line(
        d[39],
        65,
        723,
        "À retenir. La SVD s'applique aussi aux matrices rectangulaires. Un vecteur propre",
        10.5,
    )
    line(
        d[39],
        65,
        738,
        "non nul vérifie Av = kv. Il indique une direction. La valeur propre k donne le facteur",
        10.5,
    )
    line(
        d[39],
        65,
        753,
        "signé. Une valeur singulière mesure un gain positif ou nul entre deux directions.",
        10.5,
    )
    replace(
        d[43],
        "calculer l’erreur moyenne sur n observations.",
        "calculer la moyenne des erreurs au carré sur n observations.",
    )
    line(
        d[43],
        65,
        682,
        "Deux erreurs opposées peuvent s'annuler. Leurs carrés s'ajoutent.",
        11,
        True,
    )
    line(d[43], 65, 705, "Comparer trois moyennes · p. 153", 10.5, True, target=153)
    line(d[43], 305, 705, "Choisir la pénalité · p. 154", 10.5, True, target=154)
    erase(d[0], (63, 506, 533, 522))
    line(d[0], 65, 517, "Édition 1.27   /   LGIR-NOTATIONS-1.27-20261215", 10.5, True)
    plan(d[1])
    line(d[1], 325, 744, "AGILAB · Exercices et suivi · p. 68", 10, True, target=68)
    line(
        d[67],
        65,
        538,
        "AGILAB · Learning & Assessment · Importer parcours_agilab_mathematiques_ia_fr.json",
        10.3,
        True,
        target=WEB + parcours.BANK.name,
    )
    line(d[2], 65, 622, "Pour vous entraîner avec AGILAB", 15, True)
    line(
        d[2],
        65,
        650,
        "Dans Learning & Assessment, ouvrez « Programme / banque d'exercices ».",
        11,
    )
    line(
        d[2],
        65,
        668,
        "Importez le fichier JSON fourni à côté de ce guide. Commencez par le débit page 5.",
        11,
    )
    line(
        d[2],
        65,
        686,
        "Pour une réponse sans dimension, saisissez 1 dans le champ de l'unité.",
        11,
    )
    line(
        d[2],
        65,
        704,
        "Exportez votre dossier. Une semaine plus tard, essayez la variante de transfert.",
        11,
    )
    line(
        d[2],
        65,
        737,
        "Obtenir la banque du guide",
        11,
        True,
        target=WEB + parcours.BANK.name,
    )
    line(
        d[2],
        297,
        737,
        "Mode d'emploi du parcours",
        11,
        True,
        target=WEB + "README.md#parcours-agilab",
    )
    line(
        d[1],
        60,
        475,
        "Projet autonome · Choisir un modèle, tester sur une année et défendre le résultat · p. 153",
        10.5,
        True,
        target=153,
    )
    line(
        d[2],
        65,
        113,
        "Dans 2x, le signe de multiplication est sous-entendu. On lit « deux fois x ».",
        9,
        True,
        TEAL,
    )
    for n in (13, 20, 33, 34):
        replace(d[n - 1], "Réponse en fin de guide.", "Réponse p. 65.", 65)
    replace(d[57], "en fin de guide", "en page 66", 66)
    erase(d[58], (60, 77, 535, 102))
    line(d[58], 65, 96, "Synthèse des 21 étapes", 21, True)
    workshops(d[67])
    line(
        d[67],
        65,
        784,
        "Pièces jointes du PDF pour travailler hors ligne · 5 scripts, 8 notebooks, 34 SVG et un tableau CSV.",
        9.5,
        True,
        TEAL,
    )
    erase(d[71], (58, 721, 535, 748))
    line(
        d[71],
        59,
        733,
        "Résultats de l’expérience · Emmimal / correlation-blind · tableau des cinq distributions",
        10,
        True,
        target=DATA,
    )
    line(
        d[71],
        59,
        747,
        "Comparez les deux premiers taux du réseau. L’écart obtenu est-il aussi celui de la régression ?",
        9.8,
    )
    titles = {
        2: "Sommaire et parcours",
        59: "Synthèse des 21 étapes",
        68: "Ressources et ateliers",
    }
    outline = [[1, "Ouverture", 1]]
    for level, title, n in toc:
        for start, end, section, _ in PARTS:
            if n == start and level == 1:
                outline.append([1, section, start])
        outline.append([level + 1, titles.get(n, title), n])
    outline.extend(
        [
            [2, "Lecture scientifique", 151],
            [3, "Épreuve de lecture", 151],
            [3, "Corrigé et barème", 152],
        ]
    )
    d.set_toc(outline + more, collapse=1)
    bridges = {
        53: 161,
        141: 171,
        142: 179,
        161: 52,
        171: 141,
        179: 142,
        6: 44,
        40: 153,
        73: 30,
        75: 153,
        109: 155,
        111: 155,
        151: 156,
        155: 159,
        156: 160,
        14: 117,
        34: 151,
        39: 72,
        44: 6,
        49: 117,
        52: 151,
        56: 151,
        59: 63,
        60: 64,
        69: 72,
        72: 88,
        74: 75,
        95: 155,
        88: 96,
        96: 72,
        117: 49,
        147: 151,
        150: 151,
    }
    for n, p in enumerate(d, 1):
        if n != 2:
            line(p, 200, 809, "Sommaire", 8.6, True, target=2)
        if n > 1:
            line(p, 256, 809, f"Retour p. {n - 1}", 8.6, target=n - 1)
        if n < len(d):
            line(p, 446, 809, f"Suite p. {n + 1}", 8.6, True, target=n + 1)
        if n in bridges and not 76 <= n <= 150:
            line(
                p, 342, 809, f"Voir aussi p. {bridges[n]}", 8.6, True, target=bridges[n]
            )
        for lo, hi, name in LABS:
            if lo <= n <= hi:
                assert (BOOKS / name).is_file()
                if n in bridges:
                    line(
                        p,
                        313,
                        809,
                        f"Voir p. {bridges[n]}",
                        8.6,
                        True,
                        target=bridges[n],
                    )
                line(
                    p,
                    361,
                    809,
                    "Ouvrir le notebook" if n >= 117 else "Ouvrir le script",
                    8.6,
                    True,
                    target=WEB + name,
                )
                if n >= 117:
                    (r,) = p.search_for(name)
                    p.insert_link({"kind": pdf.LINK_URI, "from": r, "uri": WEB + name})
    return d.tobytes(garbage=4, deflate=True, no_new_id=True)


def companion(d):
    targets = {3: 2, 9: 33, 48: 3, 59: 6, 94: 53, 174: 57}
    for p in d:
        for q in p.get_links():
            if "Notations" in q.get("file", ""):
                q["page"] = targets[p.number + 1] - 1
                p.update_link(q)
    return d.tobytes(garbage=3, deflate=True, no_new_id=True, use_objstms=1)


def validate(d, is_guide):
    assert len(d) == (180 if is_guide else 224)
    count = 0
    for p in d:
        for q in p.get_links():
            if q["kind"] == pdf.LINK_GOTOR:
                with pdf.open(BOOKS / q["file"]) as other:
                    assert 0 <= q["page"] < len(other)
                if "Notations" in q["file"]:
                    assert q["page"] > 0
                    count += 1
        if not is_guide:
            continue
        n = p.number + 1
        links = p.get_links()
        pages = {q["page"] + 1 for q in links if q["kind"] == pdf.LINK_GOTO}
        assert all(1 <= i <= 180 for i in pages)
        assert n == 2 or 2 in pages
        assert n == 180 or n + 1 in pages
        assert "fin de guide" not in p.get_text()
        if n >= 151:
            assert "l·" not in p.get_text() and "d·" not in p.get_text()
        if n == 44:
            assert "moyenne des erreurs au carré" in p.get_text()
        if n == 40:
            assert "facteur" in p.get_text() and "Av = kv" in p.get_text()
        for lo, hi, name in LABS:
            if lo <= n <= hi:
                assert WEB + name in [q.get("uri") for q in links]
        for j, q in enumerate(links):
            if q["from"].y0 > 795:
                assert not any(q["from"].intersects(r["from"]) for r in links[:j]), n
    if is_guide:
        assert {n for _, _, n in d.get_toc()} == set(range(1, 181))
        assert "1.27" in d[0].get_text()
        assert d.embfile_count() == len(LABS) + len(FIGURES) + len(RESOURCES) + len(
            PROJECT_SVG
        ) + len(tr.FILES)
        for n, name in tr.FIGURES:
            assert d[n - 1].get_xobjects(), name
        for lo, hi, name in tr.ATELIERS:
            for n in range(lo, hi + 1):
                assert WEB + name in [q.get("uri") for q in d[n - 1].get_links()]
        for name in RESOURCES + PROJECT_SVG + tr.FILES:
            assert d.embfile_get(name) == (BOOKS / name).read_bytes()
        for number, _, name in FIGURES:
            assert d.embfile_get(name) == (BOOKS / name).read_bytes()
            assert d[number - 1].get_xobjects(), name
        for _, _, name in LABS:
            assert d.embfile_get(name) == (BOOKS / name).read_bytes()
    else:
        assert count == 7


def build():
    meta = json.loads(base(MANIFEST))
    outputs = {}
    for book in meta["books"]:
        name = book["pdf"]
        if not name.startswith(("Lire_", "IA_pour")):
            continue
        path = BOOKS / name
        raw = base(path)
        assert sha(raw) == book["sha256"]
        is_guide = name.startswith("Lire_")
        with pdf.open(stream=raw, filetype="pdf") as src:
            data = guide(src) if is_guide else companion(src)
        outputs[path] = data
        book["navigation"] = dict(
            base_commit=BASE,
            base_pdf_sha256=sha(raw),
            generator=Path(__file__).relative_to(ROOT).as_posix(),
            generator_sha256=sha(Path(__file__).read_bytes()),
        )
        with pdf.open(stream=data, filetype="pdf") as doc:
            validate(doc, is_guide)
            book.update(sha256=sha(data), bytes=len(data), pages=len(doc))
            if is_guide:
                book["edition"] = "1.27"
                book["figures_svg"] = [
                    dict(page=n, path=name, sha256=sha(doc.embfile_get(name)))
                    for n, _, name in FIGURES
                ]
                book["figures_svg"].extend(
                    dict(page=n, path=name, sha256=sha(doc.embfile_get(name)))
                    for n, name in zip((154, 155, 159), PROJECT_SVG)
                )
                book["projet_autonome"] = dict(
                    pages=[153, 160],
                    sources=[
                        dict(path=name, sha256=sha((BOOKS / name).read_bytes()))
                        for name in [PROJECT] + RESOURCES
                    ],
                )
                book["figures_svg"].extend(
                    dict(page=n, path=name, sha256=sha(doc.embfile_get(name)))
                    for n, name in tr.FIGURES
                )
                book["transformers"] = dict(
                    pages=[161, 180],
                    sources=[
                        dict(path=name, sha256=sha((BOOKS / name).read_bytes()))
                        for _, _, name in tr.CHAPTERS + tr.ATELIERS
                    ],
                    generator=Path(tr.__file__).name,
                    generator_sha256=sha(Path(tr.__file__).read_bytes()),
                )
                resources = (
                    [(x["page"], x["page"], x["path"]) for x in book["figures_svg"]]
                    + LABS
                    + [(155, 160, name) for name in RESOURCES]
                    + tr.ATELIERS
                )
                bank = parcours.build_bank(data, book["edition"], resources)
                outputs[parcours.BANK] = bank
                book["learning_assessment"] = dict(
                    path=parcours.BANK.name,
                    sha256=sha(bank),
                    table=parcours.TABLE.name,
                    table_sha256=sha(parcours.TABLE.read_bytes()),
                    generator=Path(parcours.__file__).name,
                    generator_sha256=sha(Path(parcours.__file__).read_bytes()),
                )
                book["embedded_files"] = doc.embfile_count()
                ref = book["classification_supplement"]["source"]
                ref["sha256"] = sha((BOOKS / ref["path"]).read_bytes())
                preview = book["preview"]
                pix = doc[0].get_pixmap(matrix=pdf.Matrix(1.25, 1.25))
                png = pix.tobytes("png")
                outputs[BOOKS / preview["path"]] = png
                preview.update(
                    bytes=len(png), sha256=sha(png), width=pix.width, height=pix.height
                )
    outputs[MANIFEST] = (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode()
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="Actualiser les exports de référence"
    )
    args = parser.parse_args()
    if pdf.VersionBind != "1.26.7":
        raise RuntimeError("Utiliser PyMuPDF 1.26.7")
    outputs = build()
    for path, data in outputs.items():
        current = path.read_bytes() if path.exists() else None
        if current == data:
            continue
        if not args.write:
            raise ValueError(f"Export à actualiser {path.name}")
        if path == parcours.BANK and current is None:
            continue
        if current != subprocess.check_output(
            ["git", "show", f"HEAD:{path.relative_to(ROOT)}"], cwd=ROOT
        ):
            raise ValueError(
                f"Modification concurrente ou édition différente {path.name}"
            )
    for path, data in outputs.items():
        if args.write and (not path.exists() or path.read_bytes() != data):
            path.write_bytes(data)
        print(path.name, sha(data))
