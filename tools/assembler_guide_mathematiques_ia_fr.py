"""Rejouer l'édition 2.6 depuis les PDF publics de référence (PyMuPDF 1.26.7)."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import pymupdf as pdf

if __package__:
    from . import verifier_liens_pdf_collection as liens
    from . import architecture_guide_ia_fr as arch
    from . import transformers_inference_fr as tr
    from . import preuves_et_reperes_mathematiques_ia_fr as proof
    from . import prerequis_chapitres_mathematiques_ia_fr as prereq
    from . import banque_agilab_mathematiques_ia_fr as parcours
else:
    import verifier_liens_pdf_collection as liens
    import architecture_guide_ia_fr as arch
    import transformers_inference_fr as tr
    import preuves_et_reperes_mathematiques_ia_fr as proof
    import prerequis_chapitres_mathematiques_ia_fr as prereq
    import banque_agilab_mathematiques_ia_fr as parcours

ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "livres"
BASE = "549c4360831b0a418ff6034a90c347b3f0267913"
MANIFEST = BOOKS / "les_grandes_idees_des_reseaux_publication_fr.json"
DATA = "https://github.com/Emmimal/correlation-blind/blob/main/results/tables/summary_by_dataset.csv"
PAPER = "https://proceedings.mlr.press/v70/guo17a/guo17a.pdf"
WEB = "https://github.com/jpmorard/les-grandes-idees-des-reseaux/blob/main/livres/"
INK, TEAL, PALE = (0.08, 0.19, 0.30), (0.00, 0.37, 0.40), (0.92, 0.96, 0.96)
EDITION = "2.6"
EXPERIMENTS = [
    [
        181,
        "Régression linéaire et qualité des données",
        "regression_lineaire_qualite_echantillon_fr.md",
    ],
    [185, "SVM et astuce du noyau", "svm_dimension_et_astuce_du_noyau_fr.md"],
]
TRAFFIC = [
    [189, "Échantillonner le trafic", "echantillonnage_des_flux_et_des_paquets_fr.md"],
    [193, "Fusionner des mesures", "fusion_de_mesures_et_incertitude_fr.md"],
    [197, "Compter avec HyperLogLog", "hyperloglog_compter_les_flux_distincts_fr.md"],
]
PRACTICALS = [
    [start, start + 3, "tp_" + Path(source).stem + ".ipynb"]
    for start, _, source in EXPERIMENTS + TRAFFIC + proof.CHAPTERS
]
PRACTICALS += [
    [start, start + 1, "tp_" + Path(source).stem + ".ipynb"]
    for start, _, source in proof.CHALLENGES + proof.EXTENSIONS + proof.ADVANCED
]
DIAGRAMS = [
    [181, "regression_droite_heures_creuses_fr.svg"],
    [182, "regression_mesure_influente_fr.svg"],
    [183, "regression_previsions_en_pointe_fr.svg"],
    [184, "regression_erreurs_par_regime_fr.svg"],
    [185, "svm_anneaux_non_separables_fr.svg"],
    [186, "svm_plan_troisieme_dimension_fr.svg"],
    [187, "svm_marge_et_cercle_fr.svg"],
    [188, "svm_produit_scalaire_noyau_fr.svg"],
    [189, "flux_deux_populations_fr.svg"],
    [190, "flux_chance_de_detection_fr.svg"],
    [191, "flux_deux_scores_fr.svg"],
    [192, "flux_fuite_entre_lots_fr.svg"],
    [193, "fusion_sondes_en_serie_fr.svg"],
    [194, "fusion_variance_minimale_fr.svg"],
    [195, "fusion_biais_et_precision_fr.svg"],
    [196, "fusion_branchement_et_laplacien_fr.svg"],
    [197, "hyperloglog_zeros_initiaux_fr.svg"],
    [198, "hyperloglog_registres_fr.svg"],
    [199, "hyperloglog_estimation_fr.svg"],
    [200, "hyperloglog_union_et_memoire_fr.svg"],
]
DIAGRAMS += proof.FIGURES + proof.CHALLENGE_FIGURES
DIAGRAMS += [[n, name] for n, name, *_ in proof.atlas.PLANCHES]
ANIMATIONS = [
    "svm_des_anneaux_au_plan_separateur_fr.gif",
    "k_moyennes_deux_initialisations_six_delais_fr.gif",
    "acp_rotation_de_l_axe_et_variance_projetee_fr.gif",
    "echantillonnage_precision_et_biais_de_collecte_fr.gif",
]
WEB_LAB = proof.WEB_LAB
WORKSHOP_FILES = (
    [name for _, name in DIAGRAMS]
    + [name for _, _, name in PRACTICALS]
    + ANIMATIONS
    + [WEB_LAB, proof.atlas.FICHIER]
)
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
            "IX   /   LECTURE SCIENTIFIQUE                                      AUTOÉVALUATION   /   10",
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
            line(p, 60, 717, "Énoncé · 153", 11, True, target=151)
            line(p, 200, 717, "Pondération · 159", 11, True, target=147)
            line(p, 374, 717, "Probabilités · 67", 11, True, target=93)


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
        xref = d.embfile_add(name, raw, desc=f"Figure de la page {arch.PAGE[number]}")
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
            "X   /   PROJET AUTONOME" if n < 157 else "X   /   CORRIGÉS DU PROJET",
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
                line(
                    p,
                    60,
                    759,
                    row,
                    10,
                    True,
                    target=arch.ORDER[int(row.split(" · p. ")[1]) - 1],
                )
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


def annoter_figures(doc, planches):
    """Placer une question et sa discussion en marge, sans déplacer le texte."""
    lectures = json.loads((BOOKS / "raisonner_avec_les_illustrations_fr.json").read_text(encoding="utf-8"))
    par_page = {}
    for numero, fichier in planches:
        par_page.setdefault(numero, []).append(fichier)
    for numero, noms in par_page.items():
        page = doc[numero - 1]
        cadres = sorted(
            (pdf.Rect(box) * page.transformation_matrix
             for _, _, parent, box in page.get_xobjects()
             if not parent and pdf.Rect(box).width > 350 and pdf.Rect(box).height > 45),
            key=lambda cadre: cadre.y0,
        )
        for cadre, nom in zip(cadres, noms, strict=True):
            guide = lectures[nom]
            contenu = "\n\n".join(guide[k] for k in ("question", "raisonnement", "prolongement"))
            note = page.add_text_annot((cadre.x0 - 27, cadre.y0 + 2), contenu, icon="Help")
            note.set_info(title="Lire la figure", subject=guide["question"])
            note.set_colors(stroke=(0.62, 0.88, 0.81))
            note.set_flags(note.flags & ~pdf.PDF_ANNOT_IS_PRINT)
            note.update()
            assert note.rect.x0 >= 0 and note.rect.x1 < cadre.x0
            assert not page.get_text("words", clip=note.rect)


def guide(d):
    for lo, hi, name in LABS:
        content = (BOOKS / name).read_bytes()
        xref = d.embfile_add(
            name,
            content,
            desc="Pages " + arch.sections(arch.PAGE[k] for k in range(lo, hi + 1)),
        )
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(xref, "Params/" + key, "(D:20261215)")
    for name in [*ANIMATIONS, WEB_LAB, proof.atlas.FICHIER]:
        xref = d.embfile_add(
            name,
            (BOOKS / name).read_bytes(),
            desc="252 cartes de révision · page 281"
            if name == proof.atlas.FICHIER
            else "Atelier web · page 266"
            if name == WEB_LAB
            else "Atelier animé · page 265",
        )
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(xref, "Params/" + key, "(D:20261216)")
    insert_figures(d)
    toc = d.get_toc()
    exam(d)
    more = project(d)
    more += tr.render(d, BOOKS, line, WEB)
    for part, chapters in (("XI", EXPERIMENTS), ("XII", TRAFFIC)):
        title = next(label for key, label, _, _ in arch.PARTS if key == part)
        starts = {n for n, _, _ in chapters}
        labs = [lab for lab in PRACTICALS if lab[0] in starts]
        figures = [f for f in DIAGRAMS if any(lo <= f[0] <= hi for lo, hi, _ in labs)]
        more += tr.render_chapters(
            d,
            BOOKS,
            line,
            WEB,
            part + "   " + title,
            chapters,
            labs,
            figures,
            "20261216",
            height=171,
        )
    more += proof.render(d, BOOKS, line, WEB, arch)
    # Libérer les références cycliques aux pages pour relire leurs liens avant le déplacement.
    import gc

    gc.collect()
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
    line(
        d[0],
        65,
        517,
        f"Édition {EDITION}   /   LGIR-NOTATIONS-{EDITION}-20261216",
        10.5,
        True,
    )
    arch.plan(d[1], line, erase)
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
    line(d[58], 65, 96, "Synthèse des 21 questions", 21, True)
    page_ressources = d[67]
    (fidle,) = [
        q for q in page_ressources.get_links() if "/talks/fidle/" in q.get("uri", "")
    ]
    fidle["uri"] = "https://fidle.cnrs.fr/w3/formation.html"
    page_ressources.update_link(fidle)
    del page_ressources, fidle  # arrange() recharge chaque page après permutation.
    arch.workshops(d[67], line)
    line(
        d[67],
        65,
        784,
        "Pièces jointes · 5 scripts, 44 notebooks, 89 SVG, 4 GIF, 2 ateliers HTML et 1 tableau CSV.",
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
    arch.arrange(
        d,
        toc + [[2, "Épreuve de lecture", 151], [2, "Corrigé et barème", 152]] + more,
        line,
        draw_header=prereq.renderer(BOOKS, arch.PARTS),
    )
    for n, label, dest in [
        (40, "Défi des capteurs", 251),
        (54, "Tester la droite en pointe", 181),
        (76, "Essayer le SVM", 185),
    ]:
        line(
            d[n - 1],
            372,
            747 if n == 54 else 775,
            f"{label} · p. {arch.PAGE[dest]}",
            9.5,
            True,
            target=arch.PAGE[dest],
        )
    # Un geste à reproduire dans le notebook de chaque chapitre.
    for n, action in enumerate(
        [
            "Prolonger la droite jusqu’à 80 %",
            "Déplacer l’erreur de saisie",
            "Doubler les mesures de nuit",
            "Modifier la part de pointe",
            "Essayer différentes droites",
            "Déplacer le plan de séparation",
            "Classer un signal d’amplitude 2,1",
            "Comparer les deux SVM",
            "Changer la taille du flux long",
            "Ajuster le taux de prélèvement",
            "Comparer deux règles constantes",
            "Répartir quatre paquets entre deux lots",
            "Essayer les poids égaux",
            "Faire varier le poids de A",
            "Décaler la seconde sonde",
            "Reconstituer la ligne du laplacien",
            "Répéter un identifiant",
            "Suivre le retour de A",
            "Compter les cases vides",
            "Passer de 10 à 12 bits de préfixe",
        ],
        181,
    ):
        name = next(f for lo, hi, f in PRACTICALS if lo <= n <= hi)
        line(d[arch.PAGE[n] - 1], 291, 775, action, 10, True, target=WEB + name)
    bridges = {
        **{201 + i: arch.ORDER[k - 1] for i, k in enumerate(proof.CONNECTIONS)},
        181: 70,  # Protocole de collecte
        182: 84,  # Délai atypique
        183: 76,  # Biais de sélection
        184: 78,  # Pondération
        185: 123,  # Ou exclusif
        186: 123,
        187: 72,
        188: 185,
        189: 147,  # Tirer un site ou une requête
        190: 36,  # Indépendance
        191: 74,  # Rappel et coût des erreurs
        192: 111,  # Fuite d’information
        193: 37,  # Incertitude d’une moyenne
        194: 43,  # Minimum
        195: 97,  # Copies et dépendance
        196: 41,  # Laplacien
        197: 31,  # Tirages
        198: 29,  # Adresses sur quelques bits
        199: 21,  # Logarithmes
        200: 37,  # Erreur type
        41: 243,  # Le voisinage des relais
        46: 247,  # Probabilités de transition
        47: 243,  # Stationnarité et oscillations
        48: 65,
        65: 48,
        66: 58,
        61: 3,
        62: 19,
        63: 59,
        64: 60,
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
            line(p, 190, 809, "Sommaire", 8.2, True, target=2)
        line(
            p,
            233,
            809,
            "Index" if n != 223 else "Signes",
            8,
            True,
            target=223 if n != 223 else 221,
        )
        if n > 1:
            line(
                p,
                265 if n == 223 else 261,
                809,
                f"Retour p. {n - 1}",
                8.0,
                target=n - 1,
            )
        if n < len(d):
            line(p, 446, 809, f"Suite p. {n + 1}", 8.6, True, target=n + 1)
        n = arch.ORDER[n - 1]
        if n in bridges and not 76 <= n <= 150:
            line(
                p,
                342,
                809,
                f"Voir aussi p. {arch.PAGE[bridges[n]]}",
                8.6,
                True,
                target=arch.PAGE[bridges[n]],
            )
        for lo, hi, name in LABS:
            if lo <= n <= hi:
                assert (BOOKS / name).is_file()
                if n in bridges:
                    line(
                        p,
                        313,
                        809,
                        f"Voir p. {arch.PAGE[bridges[n]]}",
                        8.6,
                        True,
                        target=arch.PAGE[bridges[n]],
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
    proof.atlas.encadres(d, BOOKS, arch, line, prereq.read(BOOKS))
    planches = [(arch.PAGE[n], f) for n, _, f in FIGURES]
    planches.extend((arch.PAGE[n], f) for n, f in tr.FIGURES + DIAGRAMS)
    planches.extend((arch.PAGE[n], f) for n, f in zip((154, 155, 159), PROJECT_SVG))
    planches.extend([
        (40, "projection_acp_deux_points_fr.svg"),
        (41, "independance_et_correlation_de_pearson_fr.svg"),
    ])
    annoter_figures(d, planches)
    return d.tobytes(garbage=4, deflate=True, no_new_id=True)


def companion(d):
    targets = {3: 2, 9: 33, 48: 3, 59: 6, 94: 53, 174: 57}
    for p in d:
        for q in p.get_links():
            if "Notations" in q.get("file", ""):
                q["page"] = arch.PAGE[targets[p.number + 1]] - 1
                p.update_link(q)
    for number, target, label in [
        (
            63,
            181,
            "Régression linéaire · Qualité des mesures et représentativité de l’échantillon",
        ),
        (
            65,
            185,
            "SVM et astuce du noyau · Ajouter une dimension pour séparer deux anneaux",
        ),
    ]:
        page = d[number - 1]
        title = f"{label} · Guide de mathématiques, p. {arch.PAGE[target]}"
        end = line(page, 43, 791, title, 9.3, True, TEAL)
        page.insert_link(
            dict(
                kind=pdf.LINK_GOTOR,
                file=parcours.PDF,
                page=arch.PAGE[target] - 1,
                to=pdf.Point(0, 0),
                **{"from": pdf.Rect(42, 780, end + 1, 794)},
            )
        )
    return d.tobytes(garbage=3, deflate=True, no_new_id=True, use_objstms=1)


def validate(d, is_guide, outputs, *, is_network=False):
    assert len(d) == (len(arch.ORDER) if is_guide else 479 if is_network else 224)
    count = 0
    for p in d:
        for q in p.get_links():
            if q["kind"] == pdf.LINK_GOTOR:
                target = BOOKS / q["file"]
                with (
                    pdf.open(stream=outputs[target], filetype="pdf")
                    if target in outputs
                    else pdf.open(target)
                ) as other:
                    assert 0 <= q["page"] < len(other), (
                        p.number + 1,
                        target,
                        q["page"],
                    )
                if "Notations" in q["file"]:
                    assert q["page"] > 0
                    count += 1
        if not is_guide:
            continue
        n = p.number + 1
        links = p.get_links()
        pages = {q["page"] + 1 for q in links if q["kind"] == pdf.LINK_GOTO}
        assert all(1 <= i <= len(d) for i in pages)
        assert n == 2 or 2 in pages
        assert (223 if n != 223 else 221) in pages
        assert n == len(d) or n + 1 in pages
        if n == 2:
            arch.validate_plan(p)
            assert all(arch.PAGE[ns[0]] in pages for _, _, _, ns in arch.PARTS)
            assert {
                arch.PAGE[k] for k, _, _ in EXPERIMENTS + TRAFFIC + proof.CHAPTERS
            } <= pages
            assert {
                219,
                221,
                223,
                226,
                229,
                231,
                233,
                235,
                237,
                239,
                241,
                243,
                245,
                247,
                249,
                251,
                253,
                255,
                257,
                259,
                261,
                263,
                265,
                267,
                269,
                271,
                273,
                275,
                277,
                279,
                281,
                289,
            } <= pages
        if n in (54, 76):
            assert arch.PAGE[{54: 181, 76: 185}[n]] in pages
        if n == len(d):
            assert any("ENSI" in q.get("file", "") for q in links)
        if arch.ORDER[n - 1] in arch.QUESTIONS:
            key = 61 if arch.QUESTIONS.index(arch.ORDER[n - 1]) < 9 else 62
            assert arch.PAGE[key] in pages
        if 95 <= arch.ORDER[n - 1] <= 116:
            assert f".py {n}" in " ".join(p.get_text().split())
        assert "fin de guide" not in p.get_text()
        assert n == 1 or n - 1 in pages
        n = arch.ORDER[n - 1]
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
        proof.validate(d, BOOKS)
        prereq.validate(d, BOOKS)
        proof.atlas.verifier(d, BOOKS, arch)
        assert {n for _, _, n in d.get_toc()} == set(range(1, len(d) + 1))
        assert f"Édition {EDITION}" in d[0].get_text()
        assert d.embfile_count() == len(LABS) + len(FIGURES) + len(RESOURCES) + len(
            PROJECT_SVG
        ) + len(tr.FILES) + len(WORKSHOP_FILES)
        for n, name in tr.FIGURES + DIAGRAMS:
            assert d[arch.PAGE[n] - 1].get_xobjects(), name
        for lo, hi, name in tr.ATELIERS + PRACTICALS:
            for n in range(lo, hi + 1):
                assert WEB + name in [
                    q.get("uri") for q in d[arch.PAGE[n] - 1].get_links()
                ]
        for name in RESOURCES + PROJECT_SVG + tr.FILES + WORKSHOP_FILES:
            assert d.embfile_get(name) == (BOOKS / name).read_bytes()
        for number, _, name in FIGURES:
            assert d.embfile_get(name) == (BOOKS / name).read_bytes()
            assert d[arch.PAGE[number] - 1].get_xobjects(), name
        for _, _, name in LABS:
            assert d.embfile_get(name) == (BOOKS / name).read_bytes()
    elif not is_network:
        assert count == 9
        for n, target in [(63, 181), (65, 185)]:
            assert any(
                q.get("file") == parcours.PDF and q.get("page") == arch.PAGE[target] - 1
                for q in d[n - 1].get_links()
            )


def actualiser_complements(doc, book):
    """Réinsérer les quatre planches des PDF de référence à leur échelle initiale."""
    for key in ("supplement", "figure_supplement"):
        entry = book.get(key, {})
        if "figure" not in entry:
            continue
        figure = entry["figure"]
        raw = (BOOKS / figure["path"]).read_bytes()
        page = doc[entry.get("pdf_page", entry["page"]) - 1]
        # Le formulaire de la figure est le seul de cette largeur.
        objects = page.get_xobjects()
        (wrapper,) = [
            x
            for x, _, parent, box in objects
            if not parent and pdf.Rect(box).width > 450
        ]
        ((target, bounds),) = [
            (x, pdf.Rect(box)) for x, _, parent, box in objects if parent == wrapper
        ]
        data = subprocess.check_output(["rsvg-convert", "--format=pdf"], input=raw)
        with pdf.open(stream=data, filetype="pdf") as svg:
            assert len(svg) == 1 and not svg[0].get_images()
            assert abs(svg[0].rect.width - bounds.width) < 0.02
            assert abs(svg[0].rect.height - bounds.height) < 0.02
            # Importer les polices et les tracés avec leurs ressources. Le cadre,
            # la transformation et les liens de la page originale restent intacts.
            tmp = doc.new_page(width=bounds.width, height=bounds.height)
            form = tmp.show_pdf_page(tmp.rect, svg, 0)
            doc.xref_copy(form, target)
            doc.delete_page(-1)
        figure["sha256"] = sha(raw)


def build():
    meta = json.loads(base(MANIFEST))
    cover = (ROOT / meta["work_cover"]["repository_path"]).read_bytes()
    meta["work_cover"].update(sha256=sha(cover), bytes=len(cover))
    outputs = {}
    for book in meta["books"]:
        name = book["pdf"]
        if name.startswith("Reseaux_"):
            supplements = [book["doppler_routing_supplement"]]
            supplements.extend(book["routing_evaluation_supplements"]["pages"])
            for supplement in supplements:
                source = supplement["source"]
                source["sha256"] = sha((BOOKS / source["path"]).read_bytes())
        if not name.startswith(("Lire_", "IA_pour", "Reseaux_")):
            continue
        path = BOOKS / name
        raw = base(path)
        assert sha(raw) == book["sha256"]
        is_guide = name.startswith("Lire_")
        with pdf.open(stream=raw, filetype="pdf") as src:
            actualiser_complements(src, book)
            if not is_guide:
                ajout = book["figure_supplement"]
                annoter_figures(src, [(ajout["pdf_page"], ajout["figure"]["path"])])
            if name.startswith("Reseaux_"):
                data = src.tobytes(
                    garbage=3, deflate=True, no_new_id=True, use_objstms=1
                )
                book.update(sha256=sha(data), bytes=len(data))
                outputs[path] = data
                continue
            data = guide(src) if is_guide else companion(src)
        outputs[path] = data
        book["navigation"] = dict(
            base_commit=BASE,
            base_pdf_sha256=sha(raw),
            generator=Path(__file__).relative_to(ROOT).as_posix(),
            generator_sha256=sha(Path(__file__).read_bytes()),
        )
        with pdf.open(stream=data, filetype="pdf") as doc:
            book.update(sha256=sha(data), bytes=len(data), pages=len(doc))
            book["relative_pdf_links"] = sum(
                q["kind"] == pdf.LINK_GOTOR for p in doc for q in p.get_links()
            )
            if is_guide:
                book["edition"] = EDITION
                book["figures_svg"] = [
                    dict(page=n, path=name, sha256=sha(doc.embfile_get(name)))
                    for n, _, name in FIGURES
                ]
                book["figures_svg"].extend(
                    dict(page=n, path=name, sha256=sha(doc.embfile_get(name)))
                    for n, name in zip((154, 155, 159), PROJECT_SVG)
                )
                book["projet_autonome"] = dict(
                    pages=[163, 170],
                    sources=[
                        dict(path=name, sha256=sha((BOOKS / name).read_bytes()))
                        for name in [PROJECT] + RESOURCES
                    ],
                )
                book["figures_svg"].extend(
                    dict(page=n, path=name, sha256=sha(doc.embfile_get(name)))
                    for n, name in tr.FIGURES + DIAGRAMS
                )
                book["atelier_web"] = dict(
                    page=266, path=WEB_LAB, sha256=sha(doc.embfile_get(WEB_LAB))
                )
                book["animations_gif"] = [
                    dict(page=265, path=name, sha256=sha(doc.embfile_get(name)))
                    for name in ANIMATIONS
                ]
                book["transformers"] = dict(
                    pages=[110, 134],
                    sections=[[110, 115], [117, 120], [125, 134]],
                    sources=[
                        dict(path=name, sha256=sha((BOOKS / name).read_bytes()))
                        for _, _, name in tr.CHAPTERS + tr.ATELIERS
                    ],
                    generator=Path(tr.__file__).name,
                    generator_sha256=sha(Path(tr.__file__).read_bytes()),
                )
                lessons = prereq.read(BOOKS)
                book["atlas_et_cartes"] = dict(
                    pages=[281, 288],
                    lecons=len(lessons),
                    experiences=14,
                    path=proof.atlas.FICHIER,
                    sha256=sha(doc.embfile_get(proof.atlas.FICHIER)),
                    generator=Path(proof.atlas.__file__).name,
                    generator_sha256=sha(Path(proof.atlas.__file__).read_bytes()),
                )
                example = (
                    doc[170]
                    .get_pixmap(
                        matrix=pdf.Matrix(2.5, 2.5), clip=pdf.Rect(48, 0, 547, 94)
                    )
                    .tobytes("png")
                )
                outputs[BOOKS / prereq.PREVIEW] = example
                book["prerequis"] = dict(
                    apercu=dict(page=171, path=prereq.PREVIEW, sha256=sha(example)),
                    pages=len(lessons),
                    liens=sum(len(row.parents) for row in lessons.values()),
                    path=prereq.SOURCE,
                    sha256=sha((BOOKS / prereq.SOURCE).read_bytes()),
                    generator=Path(prereq.__file__).name,
                    generator_sha256=sha(Path(prereq.__file__).read_bytes()),
                )
                book["reperes_et_epreuves"] = dict(
                    pages=[219, 232],
                    generator=Path(proof.__file__).name,
                    generator_sha256=sha(Path(proof.__file__).read_bytes()),
                    sources=[
                        dict(path=name, sha256=sha((BOOKS / name).read_bytes()))
                        for name in (proof.INDEX, proof.QUESTIONS)
                    ],
                )
                labs = {start: (end, name) for start, end, name in PRACTICALS}
                for key, chapters in (
                    ("experiences_regression_svm", EXPERIMENTS),
                    ("experiences_mesure_du_trafic", TRAFFIC),
                    ("demonstrations_et_consultation", proof.CHAPTERS),
                    ("defis_purdue_et_kangourou", proof.CHALLENGES),
                    ("defis_bac_et_prepa", proof.EXTENSIONS),
                    ("defis_avances", proof.ADVANCED),
                ):
                    book[key] = []
                    for start, label, source in chapters:
                        end, notebook = labs[start]
                        book[key].append(
                            dict(
                                title=label,
                                pages=[arch.PAGE[start], arch.PAGE[end]],
                                sources=[
                                    dict(
                                        path=name,
                                        sha256=sha((BOOKS / name).read_bytes()),
                                    )
                                    for name in (source, notebook)
                                ],
                            )
                        )
                resources = (
                    [(x["page"], x["page"], x["path"]) for x in book["figures_svg"]]
                    + LABS
                    + [(155, 160, name) for name in RESOURCES]
                    + tr.ATELIERS
                    + PRACTICALS
                    + [(arch.ORDER[280], arch.ORDER[287], proof.atlas.FICHIER)]
                    + [
                        (arch.ORDER[264], arch.ORDER[265], name)
                        for name in [*ANIMATIONS, WEB_LAB]
                    ]
                )
                for fig in book["figures_svg"]:
                    fig["page"] = arch.PAGE[fig["page"]]
                book["figures_svg"].sort(key=lambda x: x["page"])
                book["architecture"] = dict(
                    generator=Path(arch.__file__).name,
                    sha256=sha(Path(arch.__file__).read_bytes()),
                    parts=[
                        dict(
                            title=label + "   " + t,
                            pages=[arch.PAGE[ns[0]], arch.PAGE[ns[-1]]],
                        )
                        for label, t, _, ns in arch.PARTS
                    ],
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
                for key, entry in book.items():
                    if key != "supplement" and not key.endswith(
                        ("_supplement", "_chapter", "_chapters")
                    ):
                        continue
                    for field in ("page", "pdf_page", "anchor_page", "anchor_pdf_page"):
                        if field in entry:
                            entry[field] = arch.PAGE[entry[field]]
                    if "pages" in entry:
                        entry["pages"] = sorted(arch.PAGE[n] for n in entry["pages"])
                    for ref in entry.get("notebooks", []):
                        lo, hi = ref["pages"]
                        ref["pages"] = sorted(arch.PAGE[n] for n in range(lo, hi + 1))
                    for ref in [
                        entry.get("source"),
                        entry.get("python"),
                        *entry.get("notebooks", []),
                    ]:
                        if ref:
                            ref["sha256"] = sha((BOOKS / ref["path"]).read_bytes())
                preview = book["preview"]
                pix = doc[0].get_pixmap(matrix=pdf.Matrix(1.25, 1.25))
                png = pix.tobytes("png")
                outputs[BOOKS / preview["path"]] = png
                preview.update(
                    bytes=len(png), sha256=sha(png), width=pix.width, height=pix.height
                )
    # Contrôler les renvois sur les trois volumes en mémoire, même si les PDF sur disque
    # correspondent encore à l’édition précédente.
    for path, data in outputs.items():
        if path.suffix == ".pdf":
            with pdf.open(stream=data, filetype="pdf") as doc:
                validate(
                    doc,
                    path.name == parcours.PDF,
                    outputs,
                    is_network=path.name.startswith("Reseaux_"),
                )
    outputs[MANIFEST] = (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode()
    liens.verify(ROOT, outputs=outputs)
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
        if path in (parcours.BANK, BOOKS / prereq.PREVIEW) and current is None:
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
