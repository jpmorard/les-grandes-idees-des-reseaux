"""Composition vectorielle des preuves, de la consultation et des défis du guide."""

from io import BytesIO
import json
import re
from pathlib import Path

import pymupdf as pdf
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image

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
    assert 1 < height <= 21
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
        y = 155 + int(600 / len(entries)) * i
        size = min(
            12.2,
            407 / BOLD.text_length(title.replace("’", "'"), fontsize=1),
        )
        line(p, 65, y, title, size, True, target=url)
        line(p, 492, y, "p. " + str(page), 10.7, True, target=target(page))
        rows = wrap(detail, 11.2, 463)
        assert len(rows) <= 4
        for j, s in enumerate(rows):
            line(p, 65, y + 21 + j * 15, s, 11.2)
        p.draw_line((65, y - 19), (530, y - 19), color=RULE, width=0.7)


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

    for (n, title, source), (anchor, image) in zip(CHAPTERS, FIGURES, strict=True):
        assert first + len(toc) + 1 == n == anchor
        lab = "tp_" + Path(source).stem + ".ipynb"
        for name in (lab, image):
            ref = doc.embfile_add(name, (books / name).read_bytes(), desc=title)
            for key in ("CreationDate", "ModDate"):
                doc.xref_set_key(ref, "Params/" + key, "(D:20261216)")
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
            shortcut(
                p, 280, "Sources", [226, 226, 226, 226, 226, 227, 227][(n - 201) // 4]
            )
            if p.number + 1 == target(213):
                shortcut(p, 355, "Défi", 231)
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
                "Cinq articles à lire avec un calcul en tête",
                "Des classes préparatoires aux Olympiades",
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
    return toc


def validate(doc, books):
    """Contrôler les destinations après permutation et la couverture de la consultation."""
    data = json.loads((books / INDEX).read_text(encoding="utf-8"))

    def links(n):
        return [q for q in doc[n - 1].get_links() if q["from"].y1 < 750]

    def pages(n):
        return [q["page"] + 1 for q in links(n) if q["kind"] == pdf.LINK_GOTO]

    assert len(data["index"]) == len({r[0] for r in data["index"]}) == 121
    assert ["Biais inductif", 213, 232] in data["index"]
    for source, dest in [(213, 231), (232, 213)]:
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
    for n in (219, 229, 231):
        for a, b in [(n, n + 1), (n + 1, n)]:
            assert any(
                q.get("page") == b - 1 and 758 < q["from"].y0 < 780
                for q in doc[a - 1].get_links()
            )
    for i in range(191, 233):
        page = doc[i - 1]
        rects = [q["from"] for q in page.get_links()]
        for j, r in enumerate(rects):
            assert page.rect.contains(r) and not any(
                r.intersects(b) for b in rects[:j]
            ), (i, r)
