"""Les cartes hors ligne alimentent aussi les encadrés imprimés du guide."""

import json
from pathlib import Path
import pymupdf as pdf

FICHIER = "atlas_erreurs_et_cartes_de_revision_mathematiques_ia_fr.html"
QUESTION = "Et si l’hypothèse était fausse ?"
ENCRE = (0.08, 0.19, 0.30)
VERT = (0.00, 0.37, 0.40)
CLAIR = (0.925, 0.966, 0.964)
ROUILLE = (0.57, 0.25, 0.06)
SABLE = (1, 0.964, 0.910)
FONT = pdf.Font("helv")
GRAS = pdf.Font("hebo")


def donnees(books):
    texte = (Path(books) / FICHIER).read_text(encoding="utf-8")
    corps = texte.split('<script type="application/json" id="donnees">')[1].split(
        "</script>"
    )[0]
    obj = json.loads(corps)
    cas = [(numero, int(page), *suite) for numero, page, *suite in obj["cas"]]
    cartes = {n: (q, r) for n, q, r in obj["questions"]}
    assert len(cas) == 14 and len(cartes) == len(obj["questions"]) == 238
    assert len({q for q, _ in cartes.values()}) == len(cartes)
    assert all(q.endswith("?") and len(r) > 28 for q, r in cartes.values())
    return cas, cartes


def cibles(arch, cas):
    result = {}
    for i, (cle, _, _, pages) in enumerate(arch.PARTS[:-1]):
        assert cle == cas[i][0] and arch.ORDER[cas[i][1] - 1] in pages
        for source in pages:
            result[arch.PAGE[source]] = 282 + i // 2
    return result


def encadres(doc, books, arch, line, lecons):
    cas, cartes = donnees(books)
    assert tuple(cartes) == tuple(lecons)
    cibles_par_page = cibles(arch, cas)
    for n, (question, _) in cartes.items():
        page = doc[n - 1]
        if n in (37, 41):
            # Sur les deux anciens feuillets, aligner la mention du livre avec la navigation.
            (box,) = page.search_for("Lire les mathématiques de l’IA")
            assert box.y0 > 815
            page.add_redact_annot(box, fill=False)
            page.apply_redactions(images=0, graphics=0)
            line(page, 60, 809, "Lire les mathématiques de l’IA", 8)
        rect = pdf.Rect(60, 815, 535, 831)
        assert not page.get_text("words", clip=rect), n
        page.draw_rect(rect, fill=CLAIR, color=None, radius=0.15)
        page.draw_line(rect.tl, rect.bl, color=VERT, width=2)
        line(page, 66, 826, QUESTION, 8.35, True, VERT)
        size = min(9.0, 268 / FONT.text_length(question.replace("’", "'"), fontsize=1))
        assert size >= 8.0, (n, size, question)
        line(page, 200, 826, question, size)
        dest = cibles_par_page[n]
        line(page, 478, 826, f"Atlas · {dest}", 8.6, True, VERT)
        page.insert_link(
            {
                "kind": pdf.LINK_GOTO,
                "from": rect,
                "page": dest - 1,
                "to": pdf.Point(0, 0),
            }
        )


def paragraphe(p, line, texte, x, y, largeur, taille=11.2, gras=False, couleur=ENCRE):
    fonte = GRAS if gras else FONT
    rang = ""
    for mot in texte.split():
        suite = (rang + " " + mot).strip()
        if fonte.text_length(suite.replace("’", "'"), fontsize=taille) > largeur:
            line(p, x, y, rang, taille, gras, couleur)
            y += taille * 1.29
            rang = mot
        else:
            rang = suite
    line(p, x, y, rang, taille, gras, couleur)
    return y + taille * 1.29


def rendre(books, make, shortcut, line, web, arch):
    cas, _ = donnees(books)
    page = make(
        "Atlas des erreurs et cartes de révision",
        "XIV   /   Atelier de lecture critique",
    )
    assert page.number + 1 == arch.ORDER[280]
    paragraphe(
        page,
        line,
        "Chaque encadré « Et si l’hypothèse était fausse ? » vous propose un test. Le numéro Atlas conduit à une expérience de la même partie. Pour retrouver la réponse à votre question, ouvrez le jeu de cartes et saisissez le numéro imprimé de la leçon.",
        65,
        117,
        465,
        11.4,
    )
    line(page, 65, 191, "Une expérience par partie", 15, True)
    for i, (numero, source, titre, *_) in enumerate(cas):
        y = 218 + 21 * i
        if not i % 2:
            page.draw_rect((65, y - 14, 530, y + 6), fill=CLAIR, color=None)
        line(page, 73, y, numero, 10.4, True, VERT)
        line(page, 111, y, titre, 10.8, True, target=arch.ORDER[281 + i // 2])
        line(
            page,
            343,
            y,
            "Leçon · " + str(source),
            10.2,
            True,
            target=arch.ORDER[source - 1],
        )
        line(
            page,
            445,
            y,
            "Atlas · " + str(282 + i // 2),
            10.2,
            True,
            target=arch.ORDER[281 + i // 2],
        )
    line(page, 65, 514, "Six défis à défendre au tableau", 15, True)
    for i, (titre, dest) in enumerate(
        [
            ("Choisir la prochaine question", 269),
            ("Quatre niveaux pour un taux", 271),
            ("Décider de s’abstenir", 273),
            ("Réparer trois preuves", 275),
            ("Comparer deux perplexités", 277),
            ("Déplacer des mesures", 279),
        ]
    ):
        line(
            page,
            65 + 235 * (i % 2),
            536 + 22 * (i // 2),
            titre + " · " + str(dest),
            10.8,
            True,
            target=arch.ORDER[dest - 1],
        )
    page.draw_rect((65, 599, 530, 727), fill=SABLE, color=None, radius=0.06)
    line(page, 78, 622, "Réviser avec 252 cartes", 13.5, True, ROUILLE)
    paragraphe(
        page,
        line,
        "Enregistrez la pièce jointe HTML dont le nom commence par atlas_erreurs. Ouvrez-la dans un navigateur. Les 238 questions et les 14 expériences fonctionnent hors ligne. Filtrez par page ou par partie, puis marquez les cartes à revoir.",
        78,
        646,
        434,
        11.0,
    )
    line(
        page,
        78,
        711,
        "Sans écran, masquez les trois dernières rubriques de chaque fiche.",
        10.7,
        True,
        ROUILLE,
    )
    shortcut(page, 65, "Index", 223)
    shortcut(page, 182, "Défis", 231)
    line(page, 305, 777, "Télécharger les cartes", 10.4, True, target=web + FICHIER)
    for j, titre in enumerate(
        (
            "Des unités à la pente",
            "Des probabilités à la collecte",
            "Du réglage à la décision",
            "Des états aux jetons",
            "De la lecture au test",
            "Des représentations aux mesures",
            "Des coefficients aux étiquettes",
        )
    ):
        page = make(titre, "XIV   /   Atlas des erreurs   /   " + str(j + 1) + " sur 7")
        assert page.number + 1 == arch.ORDER[281 + j]
        for rang in (0, 1):
            ident, source, sujet, question, hyp, situation, exemple, reste = cas[
                2 * j + rang
            ]
            y = 109 + rang * 320
            page.draw_rect(
                (65, y, 530, y + 304),
                fill=CLAIR if not rang else (0.952, 0.967, 0.984),
                color=None,
                radius=0.04,
            )
            line(page, 78, y + 24, ident + "   /   " + sujet, 13.2, True, VERT)
            line(
                page,
                442,
                y + 24,
                "Leçon · " + str(source),
                10.3,
                True,
                target=arch.ORDER[source - 1],
            )
            base = paragraphe(page, line, question, 78, y + 49, 437, 12.3, True)
            base = paragraphe(page, line, situation, 78, base + 6, 437, 11.2)
            base = max(base + 14, y + 137)
            for titre_court, t in [
                ("Hypothèse", hyp),
                ("Contre-exemple", exemple),
                ("Ce qui reste", reste),
            ]:
                page.draw_line(
                    (78, base - 14),
                    (515, base - 14),
                    width=0.5,
                    color=(0.74, 0.83, 0.85),
                )
                line(
                    page,
                    78,
                    base,
                    titre_court,
                    10.4,
                    True,
                    ROUILLE if titre_court == "Contre-exemple" else VERT,
                )
                base = paragraphe(page, line, t, 172, base, 342, 10.8) + 15
            assert base - 15 <= y + 303, (ident, base - y)
        shortcut(page, 65, "Atlas", 281)
        shortcut(page, 177, "Preuves", 275)
        line(page, 305, 777, "Télécharger les cartes", 10.4, True, target=web + FICHIER)


# Les numéros 299 et 300 désignent les feuillets avant insertion des annexes.
PLANCHES = [
    (
        299,
        "svd_approximation_de_rang_un_et_residu_fr.svg",
        39,
        "Que reste-t-il du contraste après la compression ?",
        "La somme des carrés vaut 10 au départ, 9 dans la première composante et 1 dans le résidu. L’approximation par décomposition en valeurs singulières (SVD) conserve ici 90 % de cette somme au rang 1. Pourtant, on ne distingue plus la diagonale. Sur quels pixels un détecteur de diagonales pourrait-il encore s’appuyer ?",
        "https://d2l.ai/slides/pytorch/chapter_mdl-linear-algebra/mdl-svd-low-rank.html",
    ),
    (
        299,
        "descente_du_gradient_ecart_a_la_cible_fr.svg",
        68,
        "Changer le pas suffit-il pour atteindre la cible ?",
        "On part de 0 ms. Avec un pas a, l’écart à la cible de 20 ms est multiplié par 1 - 2a à chaque étape. Si ce facteur est négatif, la prévision change de côté. Sa distance à la cible diminue seulement si la valeur absolue du facteur est inférieure à 1. Après quatre étapes, comparez les distances à la cible. Elles valent 1,25 ms, 20 ms et environ 41,47 ms.",
        "https://d2l.ai/slides/pytorch/chapter_mdl-dynamics/mdl-numerical-solvers.html",
    ),
    (
        300,
        "k_moyennes_et_probabilites_de_groupe_fr.svg",
        239,
        "À mi-chemin, faut-il trancher ?",
        "Prenons deux lois normales de même poids, de moyennes 6 et 8 ms et d’écart type 1 ms. À 6 ms, la première densité est exp(2) fois la seconde. La probabilité du premier groupe vaut donc exp(2) / (1 + exp(2)). À 7 ms, les densités coïncident. Les k-moyennes choisissent alors A par convention. Le mélange attribue une probabilité de 50 % à chaque groupe.",
        "https://d2l.ai/slides/pytorch/chapter_mdl-probability-statistics/mdl-latent-em-elbo.html",
    ),
    (
        300,
        "erreur_du_modele_selon_la_part_de_pointe_fr.svg",
        174,
        "Même droite, même erreur en service ?",
        "On garde les erreurs moyennes par régime mesurées à la page 174. Si la proportion de requêtes en pointe vaut p, la moyenne pondérée vaut (1 - p) × 0 + p × 18 ms. Pour 40 % de requêtes en pointe, on obtient 7,2 ms. Cette extrapolation suppose que les deux erreurs par régime restent stables. Pourrait-on les estimer toutes deux avec la seule collecte de nuit ?",
        "https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html",
    ),
]


def planches(doc, books, make, shortcut, line, web, arch):
    for j, titre in enumerate(
        ("Rang et pas de gradient", "Groupes et représentativité")
    ):
        p = make(
            titre, "XIV   /   Expériences en images   ·   " + str(j + 1) + " sur 2"
        )
        for i, (feuillet, nom, n, question, texte, url) in enumerate(
            PLANCHES[2 * j : 2 * j + 2]
        ):
            assert p.number + 1 == feuillet == arch.ORDER[288 + j]
            y = 121 + i * 321
            fin = line(p, 65, y, question, 13.3, True, VERT)
            assert fin < 529
            donnees_svg = (books / nom).read_bytes()
            ref = doc.embfile_add(nom, donnees_svg, desc=question)
            for key in ("CreationDate", "ModDate"):
                doc.xref_set_key(ref, "Params/" + key, "(D:20261216)")
            with pdf.open(stream=donnees_svg, filetype="svg") as svg:
                with pdf.open(stream=svg.convert_to_pdf(), filetype="pdf") as source:
                    p.show_pdf_page(pdf.Rect(66, y + 14, 529, y + 156), source, 0)
            fin = paragraphe(p, line, texte, 65, y + 179, 463, 11.3)
            assert fin < y + 254, (nom, fin - y)
            line(
                p,
                65,
                y + 270,
                "Revoir la leçon · " + str(n),
                10.5,
                True,
                VERT,
                target=arch.ORDER[n - 1],
            )
            line(
                p,
                225,
                y + 270,
                "Agrandir le dessin",
                10.5,
                True,
                VERT,
                target=web + nom,
            )
            line(p, 391, y + 270, "Inspiration · D2L", 10.5, True, VERT, target=url)
        p.draw_line((65, 409), (530, 409), color=VERT, width=0.6)
        shortcut(p, 65, "Atlas", 281)
        shortcut(p, 183, "Planche précédente" if j else "Planche suivante", 290 - j)
        shortcut(p, 404, "Index", 223)


def verifier(doc, books, arch):
    for feuillet, nom, source, _, _, url in PLANCHES:
        p = doc[arch.PAGE[feuillet] - 1]
        liens = p.get_links()
        assert {nom, url} <= {
            lien.get("uri", "").split("/")[-1]
            if lien.get("uri", "").endswith(".svg")
            else lien.get("uri")
            for lien in liens
        }
        assert any(lien.get("page") == source - 1 for lien in liens)
    cas, questions = donnees(books)
    dest = cibles(arch, cas)
    for n, (q, _) in questions.items():
        page = doc[n - 1]
        links = [lien for lien in page.get_links() if lien["from"].y0 >= 814]
        assert len(links) == 1 and links[0].get("page") == dest[n] - 1, n
        texte = " ".join(page.get_text(clip=pdf.Rect(55, 813, 540, 833)).split())
        for s in (QUESTION, q, "Atlas · " + str(dest[n])):
            assert s.replace("’", "'") in texte, (n, s, texte)
    for n in range(281, 289):
        links = doc[n - 1].get_links()
        assert any(lien.get("uri", "").endswith(FICHIER) for lien in links)
        cibles_page = {
            lien["page"] + 1 for lien in links if lien["kind"] == pdf.LINK_GOTO
        }
        if n == 281:
            assert set(range(282, 289)) | {269, 271, 273, 275, 277, 279} <= cibles_page
        else:
            k = 2 * (n - 282)
            assert {281, cas[k][1], cas[k + 1][1]} <= cibles_page
