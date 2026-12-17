"""Composition vectorielle des preuves, de la consultation et des défis du guide."""

from io import BytesIO
import json
import re
from pathlib import Path

import pymupdf as pdf
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image

if __package__:
    from . import atlas_erreurs_et_cartes_de_revision_mathematiques_ia_fr as atlas
else:
    import atlas_erreurs_et_cartes_de_revision_mathematiques_ia_fr as atlas

CHAPTERS = [
    [
        201,
        "Vraisemblance et fonctions de perte",
        "vraisemblance_et_choix_de_la_perte_fr.md",
    ],
    [205, "Bases, rang et stabilité", "bases_rang_et_stabilite_numerique_fr.md"],
    [
        209,
        "Différentiation à plusieurs variables",
        "jacobienne_hessienne_et_retropropagation_fr.md",
    ],
    [
        213,
        "Optimisation et dualité",
        "convexite_dualite_et_gradient_stochastique_fr.md",
    ],
    [217, "Probabilités et information", "lois_bayes_et_information_mutuelle_fr.md"],
    [
        221,
        "Généraliser hors de l’échantillon",
        "generalisation_et_validation_independante_fr.md",
    ],
    [225, "Consulter le guide avec le RAG", "consultation_du_guide_par_rag_fr.md"],
]
FIGURES = [
    [201, "delai_ou_alerte_fr.svg"],
    [205, "deux_bases_un_vecteur_fr.svg"],
    [209, "jacobienne_deux_sorties_fr.svg"],
    [213, "minimum_et_borne_duale_fr.svg"],
    [217, "comptages_et_loi_binomiale_fr.svg"],
    [221, "dispersion_et_erreur_en_test_fr.svg"],
    [225, "consultation_question_sources_reponse_fr.svg"],
]
CHALLENGES = [
    [243, "Défi 3 · Purdue", "relais_moyenne_et_lissage_fr.md"],
    [245, "Défi 4 · Kangourou", "afficheur_et_perte_information_fr.md"],
]
EXTENSIONS = [
    [247, "Défi 5 · Bac", "messages_de_relais_en_relais_et_probabilite_limite_fr.md"],
    [249, "Défi 6 · Prépa MPI", "k_moyennes_et_choix_des_centres_initiaux_fr.md"],
    [251, "Défi 7 · CentraleSupélec PC", "acp_variance_et_alerte_des_capteurs_fr.md"],
    [
        253,
        "Défi 8 · CentraleSupélec MPI",
        "rag_tournoi_des_deux_passages_les_plus_proches_fr.md",
    ],
]
WEB_LAB = "atelier_echantillon_et_projection_mathematiques_ia_fr.html"
ADVANCED = [
    [
        255,
        "Défi 9 · Singapour et Cambridge",
        "regression_ridge_et_variables_aleatoires_singapour_cambridge_fr.md",
    ],
    [257, "Défi 10 · Tel-Aviv", "copie_de_colonne_ridge_et_lasso_tel_aviv_fr.md"],
    [
        259,
        "Défi 11 · Weizmann",
        "garantie_de_generalisation_par_validation_weizmann_fr.md",
    ],
    [261, "Défi 12 · Munich", "noyaux_et_incertitude_de_prediction_munich_fr.md"],
    [263, "Défi 13 · FIDLE", "debruitage_et_classification_des_chiffres_fidle_fr.md"],
    [
        265,
        "Défi 14 · IDRIS",
        "gradients_et_lots_inegaux_en_calcul_distribue_idris_fr.md",
    ],
    [267, "Défi 15 · Inria", "validation_par_routeur_et_fuite_de_donnees_inria_fr.md"],
    [
        269,
        "Défi 16 · FUN-MOOC",
        "sondage_stratifie_et_estimation_bayesienne_fun_mooc_fr.md",
    ],
    [
        271,
        "Défi 17 · Agrégation de maths",
        "selection_par_pivot_et_rang_des_passages_agregation_fr.md",
    ],
    [
        273,
        "Défi 18 · Agrégation de physique",
        "microlentilles_alerte_rare_et_incertitude_agregation_fr.md",
    ],
    [
        275,
        "Défi 19 · Atelier animé",
        "prevoir_simuler_et_prouver_un_calcul_de_probabilite_fr.md",
    ],
    [277, "Défi 20 · TPE", "distinguer_une_suite_inventee_de_douze_lancers_tpe_fr.md"],
    [
        279,
        "Défi 21 · Apprentissage actif",
        "apprentissage_actif_choisir_la_prochaine_question_fr.md",
    ],
    [281, "Défi 22 · Quatre niveaux", "absence_de_fausse_alerte_quatre_niveaux_fr.md"],
    [283, "Défi 23 · Abstention", "abstention_et_cout_de_la_verification_fr.md"],
    [285, "Défi 24 · Fausses preuves", "trois_fausses_preuves_a_reparer_fr.md"],
    [287, "Défi 25 · Perplexité", "perplexite_jetons_et_bits_par_octet_fr.md"],
    [
        289,
        "Défi 26 · Transport",
        "distance_de_wasserstein_et_deplacement_des_delais_fr.md",
    ],
]
CHALLENGE_FIGURES = [
    [243, "quatre_et_cinq_relais_en_anneau_fr.svg"],
    [245, "dix_chiffres_sur_sept_segments_fr.svg"],
    [247, "deux_chemins_vers_un_message_fidele_fr.svg"],
    [249, "six_delais_deux_departs_des_k_moyennes_fr.svg"],
    [251, "acp_quatre_capteurs_signal_commun_et_alerte_fr.svg"],
    [253, "rag_tournoi_huit_passages_par_distance_fr.svg"],
    [255, "regression_ridge_deux_solutions_exactes_fr.svg"],
    [257, "ridge_et_lasso_sur_deux_colonnes_identiques_fr.svg"],
    [259, "six_apprentissages_et_une_validation_independante_fr.svg"],
    [261, "noyau_gaussien_variance_pres_et_loin_du_capteur_fr.svg"],
    [263, "debruitage_du_huit_et_erreur_de_lecture_fr.svg"],
    [265, "gradients_de_deux_lots_de_tailles_differentes_fr.svg"],
    [267, "deux_decoupages_des_mesures_par_routeur_fr.svg"],
    [269, "sondage_deux_strates_une_seule_population_fr.svg"],
    [271, "partager_huit_distances_autour_d_un_pivot_fr.svg"],
    [273, "courbes_de_lumiere_et_tri_par_symetrie_fr.svg"],
    [275, "sommes_de_deux_des_denombrement_et_frequences_fr.svg"],
    [277, "compter_les_alternances_de_deux_suites_binaires_fr.svg"],
    [279, "apprentissage_actif_quatre_regles_deux_questions_fr.svg"],
    [281, "risque_d_une_classe_sans_fausse_alerte_fr.svg"],
    [283, "abstention_repondre_ou_faire_verifier_fr.svg"],
    [285, "trois_points_et_deux_regles_compatibles_fr.svg"],
    [287, "deux_decoupages_un_texte_meme_probabilite_fr.svg"],
    [289, "transport_de_deux_masses_sur_un_axe_des_delais_fr.svg"],
]
CONNECTIONS = [
    35,
    171,
    67,
    11,
    8,
    9,
    39,
    168,
    23,
    74,
    25,
    68,
    29,
    184,
    178,
    73,
    31,
    35,
    67,
    76,
    45,
    36,
    93,
    153,
    149,
    10,
    192,
    152,
]
QUESTIONS = "oraux_epreuves_et_olympiades_mathematiques_ia_fr.md"
INDEX = "index_symboles_et_references_mathematiques_ia_fr.json"
TEAL = (0, 0.37, 0.4)
INK = (0.08, 0.19, 0.30)
PALE = (0.92, 0.96, 0.96)
RULE = (0.80, 0.87, 0.89)
REGULAR = pdf.Font(fontname="helv")
BOLD = pdf.Font(fontname="hebo")


def blocks(path):
    pages = []
    for block in path.read_text(encoding="utf-8").strip().split("\n\n"):
        if block.startswith("# "):
            pages.append((block[2:], []))
        else:
            assert block and "\n" not in block, (path.name, block)
            pages[-1][1].append(block)
    return pages


def wrap(text, size, width, bold=False):
    text = text.replace("’", "'").replace("–", "-")
    assert all(ord(c) < 256 for c in text), text
    lines = []
    buf = ""
    # Maintenir les ponctuations doubles et les unités avec le mot qui précède.
    font = BOLD if bold else REGULAR
    text = re.sub(r" (?=[?!»%]|ms²?\b|bits?\b)", "\xa0", text)
    text = text.replace("« ", "«\xa0").replace("p. ", "p.\xa0")
    for group in text.split(" "):
        word = group.replace("\xa0", " ")
        trial = (buf + " " + word).strip()
        if font.text_length(trial, fontsize=size) > width:
            assert buf, word
            lines.append(buf)
            buf = word
        else:
            buf = trial
    return lines + [buf]


def math_pdf(expression, size=14):
    buf = BytesIO()
    math_to_image(
        "$" + expression + "$",
        buf,
        prop=FontProperties(size=size),
        format="pdf",
        color="#143449",
    )
    return pdf.open(stream=buf.getvalue(), filetype="pdf")


def heading(p, line, section, title):
    line(p, 65, 47, section.upper(), 9.2, True, TEAL)
    size = min(
        21,
        463 / BOLD.text_length(title.replace("’", "'"), fontsize=1),
    )
    line(p, 65, 80, title, size, True)
    p.draw_line((65, 92), (530, 92), color=RULE, width=0.9)
    line(p, 519, 809, str(p.number + 1), 9, True)


def compose(p, line, paragraphs, figure=None):
    """Calculer la hauteur avant de dessiner, en conservant les équations vectorielles."""
    images = {}
    for i, block in enumerate(paragraphs):
        if block.startswith("$$"):
            assert block.endswith("$$")
            images[i] = math_pdf(block[2:-2])
        elif block.startswith("!["):
            assert figure and block.endswith("(" + figure.name + ")")
            with pdf.open(stream=figure.read_bytes(), filetype="svg") as svg:
                images[i] = pdf.open(stream=svg.convert_to_pdf(), filetype="pdf")

    def layout(size, gap):
        y = 105
        items = []
        for i, b in enumerate(paragraphs):
            if i in images:
                src = images[i]
                rect = src[0].rect
                factor = min(
                    460 / rect.width, (158 / rect.height if b.startswith("!") else 1)
                )
                w, h = rect.width * factor, rect.height * factor
                items.append(
                    ("image", src, pdf.Rect(297.5 - w / 2, y, 297.5 + w / 2, y + h))
                )
                y += h + gap + 1
                continue
            tip = b.startswith("> ")
            answer = b.startswith("**Corrigé.**")
            head = b.startswith("## ")
            body = (
                b.removeprefix("> ")
                .removeprefix("## ")
                .replace("**Corrigé.**", "Corrigé.")
            )
            font = size + 1.6 if head else size
            pad = 9 if tip or answer else 0
            rows = wrap(body, font, 465 - pad * 2, head or tip)
            height = len(rows) * font * 1.29
            if pad:
                items.append(("box", pdf.Rect(65, y, 530, y + height + 11), tip))
                y += 5.5
            for row in rows:
                items.append(
                    (
                        "text",
                        65 + pad,
                        y + font,
                        row,
                        font,
                        head or tip,
                        TEAL if tip else INK,
                    )
                )
                y += font * 1.29
            y += 5.5 if pad else 0
            y += gap if not head else gap * 0.52
        return y - gap, items

    for size, gap in [
        (11.8, 11),
        (11.6, 10),
        (11.4, 9),
        (11.2, 8),
        (11, 7),
        (10.8, 6),
        (10.6, 5),
        (10.5, 4),
    ]:
        end, items = layout(size, gap)
        if end < 745:
            break
    else:
        raise ValueError(("Texte trop long", p.number + 1, end))
    for op, *args in items:
        if op == "text":
            line(p, *args)
        elif op == "image":
            src, rect = args
            p.show_pdf_page(rect, src, 0)
        else:
            rect, tip = args
            p.draw_rect(rect, color=None, fill=PALE if tip else (0.957, 0.970, 0.982))
            p.draw_line(rect.tl, rect.bl, width=2, color=TEAL if tip else INK)
    for src in images.values():
        src.close()


def symbols(p, line, rows, target):
    line(
        p,
        65,
        116,
        "Le sens dépend du contexte. Ouvrez la page indiquée pour retrouver la formule.",
        10.7,
    )
    assert len(rows) == 16
    for i, (expression, meaning, page) in enumerate(rows):
        y = 131 + i * 37
        if not i % 2:
            p.draw_rect((155, y, 530, y + 37), fill=(0.952, 0.973, 0.976), color=None)
        with math_pdf(expression, 12.7) as eq:
            r = eq[0].rect
            scale = min(1, 80 / r.width, 31 / r.height)
            half_w, half_h = scale * r.width / 2, scale * r.height / 2
            p.show_pdf_page(
                pdf.Rect(111 - half_w, y + 18 - half_h, 111 + half_w, y + 18 + half_h),
                eq,
                0,
            )
        assert REGULAR.text_length(meaning.replace("’", "'"), fontsize=10.6) < 320
        line(p, 165, y + 22, meaning, 10.6)
        line(p, 493, y + 22, f"p. {page}", 10.4, True, target=target(page))


def index_sections(rows):
    """Conserver les trois repères alphabétiques du sommaire."""
    labels = [r[0] for r in rows]
    d = labels.index("Dualité")
    m = labels.index("Moyenne harmonique")
    return rows[:d], rows[d:m], rows[m:]


def topics(p, line, rows, target):
    line(
        p,
        65,
        116,
        "Cliquez sur le premier numéro pour aborder la notion, sur le second pour la reprendre.",
        10.7,
    )
    height = (len(rows) + 1) // 2
    assert 1 < height <= 28
    for i, (label, *pages) in enumerate(rows):
        column, row = divmod(i, height)
        x = 65 + 241 * column
        y = 150 + row * 570 / (height - 1)
        size = min(10.8, 160 / REGULAR.text_length(label.replace("’", "'"), fontsize=1))
        line(p, x, y, label, size)
        assert len(pages) in (1, 2)
        for k, page in enumerate(pages):
            line(p, x + 170 + 28 * k, y, str(page), 10.5, True, target=target(page))
        p.draw_line((x, y + 8), (x + 221, y + 8), color=RULE, width=0.55)


def references(p, line, entries, target):
    line(
        p,
        65,
        116,
        "Le titre ouvre la source. Le numéro de page ramène au calcul du guide.",
        10.7,
    )
    for i, (title, url, detail, page) in enumerate(entries):
        y = 150 + int(600 / len(entries)) * i
        size = min(
            12.2,
            407 / BOLD.text_length(title.replace("’", "'"), fontsize=1),
        )
        line(p, 65, y, title, size, True, target=url)
        line(p, 492, y, "p. " + str(page), 10.7, True, target=target(page))
        rows = wrap(detail, 10.2, 463)
        assert 15 + 12 * (len(rows) - 1) + 3 < int(600 / len(entries)) - 12, (
            title,
            rows,
        )
        for j, s in enumerate(rows):
            line(p, 65, y + 15 + j * 12, s, 10.2)
        p.draw_line((65, y - 12), (530, y - 12), color=RULE, width=0.7)


def render(doc, books, line, web, arch):
    toc = []

    def target(page):
        return arch.ORDER[page - 1]

    first = len(doc)
    width, height = doc[0].rect.width, doc[0].rect.height
    for _ in range(first, len(arch.ORDER)):
        doc.new_page(width=width, height=height)

    def make(title, section):
        p = doc[first + len(toc)]
        toc.append([2, title, p.number + 1])
        heading(p, line, section, title)
        p.draw_line((65, 756), (530, 756), color=RULE, width=0.7)
        return p

    def shortcut(p, x, label, n):
        line(p, x, 777, label + " · " + str(n), 10.4, True, target=target(n))

    def embed(title, source, image):
        lab = "tp_" + Path(source).stem + ".ipynb"
        for name in (lab, image):
            ref = doc.embfile_add(name, (books / name).read_bytes(), desc=title)
            for key in ("CreationDate", "ModDate"):
                doc.xref_set_key(ref, "Params/" + key, "(D:20261216)")
        return lab

    for (n, title, source), (anchor, image) in zip(CHAPTERS, FIGURES, strict=True):
        assert first + len(toc) + 1 == n == anchor
        lab = embed(title, source, image)
        pages = blocks(books / source)
        assert len(pages) == 4
        for i, (subtitle, body) in enumerate(pages):
            p = make(
                subtitle,
                arch.PART[n] + "   /   " + title + "   ·   " + str(i + 1) + " sur 4",
            )
            compose(p, line, body, books / image if i == 0 else None)
            line(
                p,
                65,
                777,
                "Reprendre le calcul en Python",
                10.4,
                True,
                target=web + lab,
            )
            if p.number + 1 != target(209):
                shortcut(
                    p,
                    280,
                    "Sources",
                    [226, 226, 226, 226, 226, 227, 227][(n - 201) // 4],
                )
            if p.number + 1 == target(209):
                shortcut(p, 279, "Codes", 277)
                shortcut(p, 346, "Trajets", 279)
            elif p.number + 1 == target(213):
                shortcut(p, 355, "Défi", 231)
            elif p.number + 1 == target(198):
                shortcut(p, 355, "Défi", 245)
            elif p.number + 1 == target(206):
                shortcut(p, 355, "Défi", 255)
            elif p.number + 1 == target(216):
                shortcut(p, 355, "Défi", 243)
            shortcut(p, 411, "Oral" if n < 225 else "Épreuve", 219 if n < 225 else 229)

    pages = blocks(books / QUESTIONS)
    data = json.loads((books / INDEX).read_text(encoding="utf-8"))
    assert len(pages) == 6
    for n in range(219, 233):
        if n in (219, 220, 229, 230, 231, 232):
            i = (219, 220, 229, 230, 231, 232).index(n)
            title, body = pages[i]
            p = make(
                title,
                "XIV   /   "
                + ["Oral de prépa", "Épreuve de transfert", "Olympiades"][i // 2],
            )
            compose(p, line, body)
            shortcut(p, 65, "Énoncé" if i % 2 else "Corrigé", n - 1 if i % 2 else n + 1)
            shortcut(p, 250, "Sources", 226 if i in (2, 3) else 228)
            if n == 232:
                shortcut(p, 146, "Généraliser", 213)
                shortcut(p, 330, "Actif", 269)
            if n in (231, 232):
                notebook = "tp_" + Path(CHAPTERS[5][2]).stem + ".ipynb"
                line(
                    p, 384, 777, "Vérifier en Python", 10.4, True, target=web + notebook
                )
            else:
                shortcut(p, 418, "Index", 223)
        else:
            title = [
                "Symboles du calcul et de l’algèbre",
                "Symboles des probabilités et des modèles",
                "Index · ACP à données manquantes",
                "Index · Dualité à moindres carrés",
                "Index · Moyenne harmonique à vraisemblance",
                "Manuels et cours pour refaire les preuves",
                "Articles, ateliers et didactique",
                "Cours, concours et problèmes ouverts à tous",
            ][n - 221]
            p = make(title, "XIV   /   Consultation")
            if n <= 222:
                symbols(p, line, data["symboles"][n - 221], target)
            elif n <= 225:
                topics(p, line, index_sections(data["index"])[n - 223], target)
            else:
                references(p, line, data["references"][n - 226], target)
            for j, (label, dest) in enumerate(
                [
                    ("Signes", 221),
                    ("A", 223),
                    ("D", 224),
                    ("M", 225),
                    ("Sources", 226),
                    ("Défis", 231),
                ]
            ):
                shortcut(p, [65, 157, 221, 287, 354, 460][j], label, dest)
        assert p.number + 1 == target(n)
    for (start, name, source), (anchor, figure) in zip(
        CHALLENGES + EXTENSIONS + ADVANCED, CHALLENGE_FIGURES, strict=True
    ):
        assert first + len(toc) + 1 == start == anchor
        lab = embed(name, source, figure)
        pages = blocks(books / source)
        assert len(pages) == 2
        # Une seule ligne Markdown alimente l’énoncé et le corrigé imprimés.
        ressources = []
        if pages[0][1][-1].startswith("[FIDLE"):
            bloc = pages[0][1].pop()
            ressources = re.findall(r"\[([^\]]+)\]\((https://[^\s()]+)\)", bloc)
            assert (
                len(ressources) == 3
                and " · ".join(f"[{label}]({url})" for label, url in ressources) == bloc
            )
        for offset, (title, body) in enumerate(pages):
            n = arch.PAGE[start] + offset
            p = make(title, "XIV   /   " + name + ("   /   Corrigé" if offset else ""))
            assert p.number + 1 == target(n)
            compose(p, line, body, books / figure if offset == 0 else None)
            if ressources:
                assert not p.get_text("words", clip=pdf.Rect(60, 710, 535, 752))
                p.draw_rect((65, 713, 530, 743), color=None, fill=PALE, radius=0.12)
                for x, limite, (label, url) in zip(
                    (76, 254, 421), (247, 412, 528), ressources, strict=True
                ):
                    fin = line(p, x, 732, label, 10.4, True, target=url)
                    assert fin < limite
            shortcut(
                p, 65, "Énoncé" if offset else "Corrigé", n - 1 if offset else n + 1
            )
            label, page = {
                233: ("Graphes", 101),
                234: ("Valeurs propres", 38),
                235: ("Risque de Bayes", 78),
                236: ("Biais inductif", 232),
                237: ("Probabilités", 30),
                238: ("Markov", 102),
                239: ("Moyenne", 37),
                240: ("Minimum", 28),
                241: ("Projection", 40),
                242: ("Covariance", 38),
                243: ("Classer", 216),
                244: ("Vérifier", 217),
                245: ("Ridge", 198),
                246: ("Biais et variance", 211),
                247: ("Colonnes", 196),
                248: ("Pénalité", 198),
                249: ("Markov", 212),
                250: ("Validation", 213),
                251: ("Noyau", 178),
                252: ("Covariance", 38),
                253: ("Afficheur", 235),
                254: ("Coût", 78),
                255: ("Gradient", 23),
                256: ("Pas", 206),
                257: ("Échantillon", 173),
                258: ("Fuite", 93),
                259: ("Collecte", 173),
                260: ("Bayes", 208),
                261: ("Tournoi", 243),
                262: ("Coût", 244),
                263: ("Rappel", 80),
                264: ("Incertitude", 184),
                265: ("Projection", 241),
                266: ("Moyennes", 239),
                267: ("Test", 257),
                268: ("Oral", 219),
                269: ("Olympiades", 231),
                270: ("Généraliser", 213),
                271: ("TPE", 267),
                272: ("Fréquence", 212),
                273: ("RAG", 218),
                274: ("Décision", 78),
                275: ("Réfuter", 151),
                276: ("Convexité", 203),
                277: ("Entropie", 209),
                278: ("Jetons", 125),
                279: ("Divergence", 209),
                280: ("Moyenne", 37),
            }[n]
            shortcut(p, 162, label, page)
            if n == 268:
                shortcut(p, 230, "Essais", 271)
            external = {
                269: (
                    "Dasgupta",
                    "https://cseweb.ucsd.edu/~dasgupta/papers/twoface.pdf",
                ),
                271: (
                    "OpenIntro",
                    "https://openintro-ims.netlify.app/inference-one-prop",
                ),
                272: (
                    "NIST",
                    "https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm",
                ),
                273: (
                    "Rejet",
                    "https://www.jmlr.org/papers/volume24/21-0048/21-0048.pdf",
                ),
                275: (
                    "O. Levin",
                    "https://discrete.openmathbooks.org/pdfs/dmoi4.pdf#page=82",
                ),
                277: (
                    "D2L · Codes",
                    "https://d2l.ai/slides/pytorch/chapter_mdl-information-theory/mdl-coding-compression.html",
                ),
                279: (
                    "D2L · Trajets",
                    "https://d2l.ai/slides/pytorch/chapter_mdl-information-theory/mdl-test-functions-transport.html",
                ),
                266: ("Atelier web", web + WEB_LAB),
                267: (
                    "TPE original",
                    "https://www.lirmm.fr/~baget/prg/fortuna/downloads/TPE_BJLM_Nevers2018.pdf#page=19",
                ),
                268: (
                    "Éduscol",
                    "https://eduscol.education.fr/document/15958/download#page=3",
                ),
            }
            if n in external:
                label, url = external[n]
                line(p, 303, 777, label, 10.4, True, target=url)
            else:
                bibliography = (
                    281
                    if n >= 269
                    else (
                        226
                        if n in (245, 259, 260)
                        else 227
                        if n in (234, 265) or 251 <= n <= 258
                        else 228
                    )
                )
                shortcut(p, 303, "Atlas" if n >= 269 else "Sources", bibliography)
            line(p, 397, 777, "Essayer en Python", 10.4, True, target=web + lab)
    atlas.rendre(books, make, shortcut, line, web, arch)
    atlas.planches(doc, books, make, shortcut, line, web, arch)
    return toc


def validate(doc, books):
    """Contrôler les destinations après permutation et la couverture de la consultation."""
    data = json.loads((books / INDEX).read_text(encoding="utf-8"))

    def links(n):
        return [q for q in doc[n - 1].get_links() if q["from"].y1 < 750]

    def pages(n):
        return [q["page"] + 1 for q in links(n) if q["kind"] == pdf.LINK_GOTO]

    assert len(data["index"]) == len({r[0] for r in data["index"]}) == 155
    assert ["Biais inductif", 213, 232] in data["index"]
    for n in (253, 254, 255, 256):
        liens = [
            q["uri"]
            for q in links(n)
            if q["kind"] == pdf.LINK_URI and 710 < q["from"].y0 < 745
        ]
        assert len(liens) == 3 and liens[0].startswith(
            "https://fidle.cnrs.fr/w3/archives/"
        )
        assert liens[1].startswith("https://www.youtube.com/watch?v=")
        assert (
            "K3AE4" in liens[2]
            if n < 255
            else "tp_distributed_data_parallel" in liens[2]
        )
    for source, dest in [
        (213, 231),
        (216, 243),
        (198, 245),
        (206, 255),
        (232, 213),
        (233, 101),
        (234, 38),
        (235, 78),
        (236, 232),
        (237, 30),
        (238, 102),
        (239, 37),
        (240, 28),
        (241, 40),
        (242, 38),
        (243, 216),
        (244, 217),
        (245, 198),
        (246, 211),
        (247, 196),
        (248, 198),
        (249, 212),
        (250, 213),
        (251, 178),
        (252, 38),
        (253, 235),
        (254, 78),
        (255, 23),
        (256, 206),
        (257, 173),
        (258, 93),
        (259, 173),
        (260, 208),
        (261, 243),
        (262, 244),
        (263, 80),
        (264, 184),
        (265, 241),
        (266, 239),
        (267, 257),
        (268, 219),
        (232, 269),
        (268, 271),
        (269, 231),
        (270, 213),
        (271, 267),
        (272, 212),
        (273, 218),
        (274, 78),
        (275, 151),
        (276, 203),
        (277, 209),
        (278, 125),
        (279, 209),
        (280, 37),
    ]:
        assert any(
            q.get("page") == dest - 1 and 758 < q["from"].y0 < 780
            for q in doc[source - 1].get_links()
        )
    for i, rows in enumerate(data["symboles"], 221):
        visible = [obj for obj in doc[i - 1].get_xobjects() if obj[2] == 0]
        assert len(rows) == len(visible) == 16
        assert pages(i) == [row[-1] for row in rows]
    for i, part in enumerate(index_sections(data["index"])):
        assert pages(223 + i) == [n for _, *ns in part for n in ns]
    for i, rows in enumerate(data["references"], 226):
        assert pages(i) == [p for _, _, _, p in rows]
        assert [q.get("uri") for q in links(i) if q["kind"] == pdf.LINK_URI] == [
            url for _, url, _, _ in rows
        ]
    for n in (
        219,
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
    ):
        for a, b in [(n, n + 1), (n + 1, n)]:
            assert any(
                q.get("page") == b - 1 and 758 < q["from"].y0 < 780
                for q in doc[a - 1].get_links()
            )
    for i in range(191, 291):
        page = doc[i - 1]
        rects = [q["from"] for q in page.get_links()]
        for j, r in enumerate(rects):
            assert page.rect.contains(r) and not any(
                r.intersects(b) for b in rects[:j]
            ), (i, r)
