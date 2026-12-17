"""Ordre pédagogique du guide. Les identifiants des feuillets restent stables."""

import re
import pymupdf as pdf

PARTS = [
    [
        "I",
        "Retrouver les fondamentaux",
        "Lire une notation et construire une matrice.",
        [3, 4, 5, 28, 6, 7, 8, 9, 38, 19, 21, 22, 24, 25, 29],
    ],
    [
        "II",
        "Comprendre les variations",
        "Passer de la pente au choix d’un réglage.",
        [15, 10, 11, 12, 13, 14, 16, 23, 26, 27, 42, 43],
    ],
    [
        "III",
        "Raisonner avec des probabilités",
        "Choisir le bon groupe et quantifier une incertitude.",
        [30, 31, 32, 33, 35, 36, 37],
    ],
    [
        "IV",
        "Explorer les données",
        "De la dispersion aux limites de la corrélation.",
        [
            70,
            39,
            40,
            71,
            69,
            76,
            77,
            78,
            79,
            80,
            81,
            82,
            83,
            84,
            85,
            86,
            87,
            88,
            89,
            90,
            91,
            92,
            95,
            96,
            97,
            98,
            99,
            100,
        ],
    ],
    [
        "V",
        "Apprendre à partir des données",
        "Construire un neurone, calculer sa perte et le corriger.",
        [44, 45, 93, 94, 117, 118, 119, 120, 121, 49, 122, 123, 124],
    ],
    [
        "VI",
        "Évaluer et décider",
        "Distinguer erreur inévitable, seuil et coût de décision.",
        [
            73,
            72,
            74,
            75,
            34,
            101,
            102,
            103,
            104,
            105,
            106,
            107,
            108,
            109,
            110,
            111,
            112,
            113,
            114,
            115,
            116,
        ],
    ],
    [
        "VII",
        "Comprendre les architectures d’IA",
        "Du filtre au réseau convolutif et de Markov à Bellman.",
        [17, 18, 41, 46, 47, 48, 54, 55],
    ],
    [
        "VIII",
        "Comprendre les Transformers",
        "Calculer l’attention, générer et chiffrer le coût.",
        [
            51,
            52,
            53,
            161,
            162,
            163,
            164,
            165,
            166,
            20,
            167,
            168,
            169,
            170,
            139,
            140,
            141,
            142,
            171,
            172,
            173,
            174,
            175,
            176,
            177,
            178,
            179,
            180,
            143,
            144,
        ],
    ],
    [
        "IX",
        "Développer son esprit critique",
        "Vérifier un raisonnement et interroger un article.",
        [
            50,
            56,
            125,
            126,
            127,
            128,
            129,
            130,
            131,
            132,
            133,
            134,
            135,
            136,
            137,
            138,
            151,
            152,
        ],
    ],
    [
        "X",
        "Démontrer sa compréhension",
        "Résoudre sans aide puis défendre une décision.",
        [59, 60, 145, 146, 147, 148, 149, 150, 153, 154, 155, 156, 157, 158, 159, 160],
    ],
    [
        "XI",
        "Mettre deux modèles à l’épreuve",
        "Tester une droite en pointe et séparer deux anneaux avec un SVM.",
        list(range(181, 189)),
    ],
    [
        "XII",
        "Mesurer le trafic",
        "Choisir l’unité de tirage, combiner les sondes et compter les flux distincts.",
        list(range(189, 201)),
    ],
    [
        "XIII",
        "Relier les modèles par la preuve",
        "Passer d’une mesure à une perte, établir un minimum et contrôler une prévision.",
        list(range(201, 225)),
    ],
    [
        "XIV",
        "Consultation et mise à l’épreuve",
        "Interroger le guide, retrouver une formule et défendre une solution.",
        list(range(225, 301)),
    ],
    [
        "Annexes",
        "Corrigés et ressources",
        "Vérifier ses réponses et retrouver les sujets ENSI.",
        [61, 62, 63, 64, 65, 57, 67, 58, 68, 66],
    ],
]
ORDER = [1, 2] + [n for _, _, _, ns in PARTS for n in ns]
assert sorted(ORDER) == list(range(1, 301))
PAGE = {old: i for i, old in enumerate(ORDER, 1)}
PART = {n: label for label, _, _, ns in PARTS for n in ns}
QUESTIONS = [
    3,
    6,
    7,
    9,
    10,
    14,
    16,
    17,
    18,
    19,
    30,
    32,
    42,
    44,
    46,
    49,
    50,
    51,
    52,
    55,
    56,
]


def ranges(numbers):
    out = []
    for n in sorted(set(numbers)):
        if out and out[-1][1] == n - 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return out


def sections(numbers):
    return ", ".join(str(a) if a == b else f"{a} à {b}" for a, b in ranges(numbers))


TRAFFIC_LINKS = [
    (60, "Flux et paquets", 189),
    (224, "Fusion des mesures", 193),
    (406, "HyperLogLog", 197),
]


# Les liens utilisent les identifiants stables, les numéros imprimés suivent PAGE.
ROUTES = [
    (
        "I",
        "III",
        "Reprendre les bases",
        "Commencez par lire 2x",
        "comme « deux fois x ».",
    ),
    ("III", "VI", "Analyser des données", "Pourquoi deux modèles", "se trompent-ils ?"),
    (
        "V",
        "IX",
        "Lire un article d’IA",
        "Testez votre lecture",
        f"à la page {PAGE[151]}.",
    ),
]
COMPLEMENTS = [
    (190, 268, "Sondage", 269),
    (278, 338, "Rang", 271),
    (349, 425, "Alertes", 273),
    (437, 535, "Animations", 275),
]
SHORTCUTS = [
    (
        "Expérimenter",
        60,
        191,
        [
            ("Projet autonome", 153),
            ("Régression et collecte", 181),
            ("SVM et noyaux", 185),
            *((title, n) for _, title, n in TRAFFIC_LINKS),
            ("K-moyennes · MPI", 249),
            ("Ridge · Cambridge", 255),
            ("Débruitage · FIDLE", 263),
        ],
    ),
    (
        "Démontrer",
        206,
        294,
        [
            ("Pertes", 201),
            ("Bases et rang", 205),
            ("Dérivées", 209),
            ("Dualité", 213),
            ("Lois", 217),
            ("Test", 221),
            ("ACP · PC", 251),
            ("Lasso", 257),
            ("Garantie", 259),
        ],
    ),
    (
        "S’entraîner",
        309,
        434,
        [
            ("Oral de prépa", 229),
            ("Épreuve", 239),
            ("Défis des Olympiades", 241),
            ("Défi de Purdue", 243),
            ("Défi du Kangourou", 245),
            ("Relais · Bac", 247),
            ("Lots · IDRIS", 265),
            ("Routeurs · Inria", 267),
            ("Sujets ENSI", 66),
        ],
    ),
    (
        "Consulter",
        449,
        535,
        [
            ("RAG", 225),
            ("Tournoi", 253),
            ("Noyaux", 261),
            ("Signes", 231),
            ("Index", 233),
            ("Sources", 236),
            ("Collection", 58),
            ("Oral TPE", 277),
            ("AGILAB", 68),
        ],
    ),
]
VIDEO = "https://www.youtube.com/watch?v=ZkvyauNjBHM"


def plan(p, line, erase):
    """Séparer le choix d’un parcours, la table des parties et les accès directs."""
    for q in p.get_links():
        p.delete_link(q)
    erase(p, (30, 12, 560, 790))
    p.draw_rect((30, 12, 560, 790), color=None, fill=(1, 1, 1))
    ink = (0.08, 0.19, 0.30)
    muted = (0.22, 0.32, 0.40)
    teal = (0.0, 0.37, 0.40)
    rule = (0.81, 0.86, 0.88)
    accents = [teal, (0.14, 0.32, 0.56), (0.38, 0.26, 0.53)]

    # Mesurer les caractères accentués avec la police effectivement imprimée.
    normal, bold = pdf.Font(fontname="helv"), pdf.Font(fontname="hebo")

    def fit(left, end, y, text, size, colour, strong=False):
        font = bold if strong else normal
        stop = left + font.text_length(text.replace("’", "'"), fontsize=size)
        assert stop <= end, (text, stop, end)
        line(p, left, y, text, size, strong, colour)
        return stop

    def right(x, y, text, size, colour=teal):
        width = bold.text_length(text, fontsize=size)
        line(p, x - width, y, text, size, True, colour)
        return x - width

    def link(box, target):
        p.insert_link(
            {
                "kind": pdf.LINK_GOTO,
                "from": pdf.Rect(box),
                "page": target - 1,
                "to": pdf.Point(0, 0),
            }
        )

    def title(y, label):
        edge = line(p, 60, y, label, 15, True)
        p.draw_line((edge + 12, y - 4), (535, y - 4), color=rule, width=0.6)

    line(p, 60, 30, "LIRE LES MATHÉMATIQUES DE L’IA", 8.5, True, teal)
    right(535, 30, "SOMMAIRE", 8.5, muted)
    line(p, 60, 58, "Trois parcours à votre rythme", 23, True)
    groups = {label: ns for label, _, _, ns in PARTS}
    for i, (first, last, label, one, two) in enumerate(ROUTES):
        x = 60 + 162 * i
        end = x + 151
        accent = accents[i]
        tint = tuple(0.93 + 0.07 * c for c in accent)
        start = groups[first][0]
        finish = groups[last][-1]
        p.draw_rect((x, 71, end, 151), radius=0.08, fill=tint, color=None)
        p.draw_line((x + 10, 72), (end - 10, 72), color=accent, width=2)
        line(
            p,
            x + 10,
            89,
            f"{first} à {last}   ·   p. {PAGE[start]} à {PAGE[finish]}",
            9.3,
            True,
            accent,
        )
        p.draw_line((end - 22, 85.5), (end - 11, 85.5), color=accent, width=1.2)
        p.draw_polyline(
            [(end - 15, 81.7), (end - 11, 85.5), (end - 15, 89.3)],
            color=accent,
            width=1.2,
        )
        fit(x + 10, end - 7, 109, label, 11.8, ink, True)
        test = first == "V"
        text_colour = accent if test else muted
        fit(x + 10, end - 6, 127, one, 10.4, text_colour)
        stop = fit(x + 10, end - 6, 140, two, 10.4, text_colour)
        link((x, 71, end, 114 if test else 151), start)
        if test:
            p.draw_line((x + 10, 142.5), (stop, 142.5), color=accent, width=0.55)
            link((x, 115, end, 151), 151)

    title(177, "Le guide par partie")
    for i, (label, name, detail, ns) in enumerate(PARTS):
        y = 197 + 26.2 * i
        if label == "Annexes":
            line(p, 89, y, "Annexes   ·   " + name, 11.7, True, ink)
        else:
            line(p, 60, y, label, 10.5, True, teal)
            line(p, 89, y, name, 11.7, True, ink)
        fit(89, 449, y + 11.7, detail, 10, muted)
        right(535, y, f"p. {PAGE[ns[0]]} à {PAGE[ns[-1]]}", 10.3)
        link((59, y - 11, 449, y + 14.5), ns[0])
        link((450, y - 11, 536, y + 14.5), ns[0])

    line(p, 60, 593, "Accès directs", 15, True)
    for x, end, caption, source in COMPLEMENTS:
        fit(x, end - 23, 592, caption, 9.5, teal, True)
        right(end, 592, str(PAGE[source]), 9.5)
        link((x - 2, 581, end + 2, 597), source)
    for caption, x, end, entries in SHORTCUTS:
        line(p, x, 609, caption.upper(), 9.2, True, teal)
        p.draw_line((x, 614), (end, 614), color=rule, width=0.8)
        for i, (text, target) in enumerate(entries):
            y = 626 + 13.4 * i
            width = bold.text_length(str(PAGE[target]), fontsize=9.6)
            fit(x, end - width - 7, y, text, 9.6, ink)
            right(end, y, str(PAGE[target]), 9.6)
            link((x - 1, y - 10.4, end + 1, y + 2.95), target)

    p.draw_rect((60, 738, 535, 762), color=None, fill=(0.93, 0.96, 0.965), radius=0.16)
    line(p, 69, 753.5, "Corrigés", 10, True, teal)
    fit(118, 332, 753.5, "Cliquez sur le code de la question dans le titre.", 9.6, ink)
    p.draw_line((425, 743), (425, 757), color=rule, width=0.8)
    for x, end, code, n in [(339, 414, "Q1 à Q9", 61), (436, 526, "Q10 à Q21", 62)]:
        line(p, x, 753.5, code, 9.5, True, teal)
        right(end, 753.5, f"p. {PAGE[n]}", 9.5)
        link((x - 4, 738, end + 4, 762), n)
    p.draw_circle((67, 778), 6.5, color=None, fill=teal)
    p.draw_polyline(
        [(65.5, 774.8), (70.5, 778), (65.5, 781.2)],
        closePath=True,
        color=None,
        fill=(1, 1, 1),
    )
    edge = line(p, 80, 781.5, "Vidéo de Céline De Luca", 9.7, True, teal)
    p.insert_link(
        {"kind": pdf.LINK_URI, "from": pdf.Rect(59, 768, edge + 3, 788), "uri": VIDEO}
    )
    for i, (label, src) in enumerate(
        [
            ("Choix", 279),
            ("Essais", 281),
            ("Abstention", 283),
            ("Preuves", 285),
            ("Perplexité", 287),
            ("Transport", 289),
            ("Atlas", 291),
            ("Images", 299),
        ]
    ):
        x = 210 + 83 * (i % 4)
        y = 774 + 16 * (i // 4)
        end = line(p, x, y, f"{label} {PAGE[src]}", 9.4, True, teal)
        assert end <= x + 80
        link((x - 2, y - 10, end + 2, y + 4), src)


def validate_plan(p):
    """Contrôler le sommaire après la remise en ordre des feuillets."""
    links = p.get_links()
    for i, link in enumerate(links):
        rect = link["from"]
        assert p.rect.contains(rect) and not rect.is_empty
        assert not any(rect.intersects(q["from"]) for q in links[:i]), link

    def destination(text, source, clip=None):
        hits = p.search_for(text.replace("’", "'"), clip=clip)
        assert len(hits) == 1, text
        pos = (hits[0].tl + hits[0].br) * 0.5
        (link,) = [q for q in links if pos in q["from"]]
        assert link.get("page") == PAGE[source] - 1, (text, link)
        return link["from"]

    groups = {label: ns[0] for label, _, _, ns in PARTS}
    for first, _, label, _, _ in ROUTES:
        destination(label, groups[first])
    destination("Testez votre lecture", 151)
    for x, end, caption, source in COMPLEMENTS:
        destination(caption, source, clip=pdf.Rect(x - 3, 580, end + 3, 599))
    for _, x, end, entries in SHORTCUTS:
        for text, source in entries:
            # Restreindre la recherche à la colonne. « Test » apparaît dans deux colonnes.
            box = destination(text, source, clip=pdf.Rect(x - 1, 615, end + 1, 735))
            assert p.get_textbox(box).strip().endswith(str(PAGE[source])), text
    for code, source in [("Q1 à Q9", 61), ("Q10 à Q21", 62)]:
        destination(code, source)
    assert [q["uri"] for q in links if q["kind"] == pdf.LINK_URI] == [VIDEO]


def workshops(p, line):
    line(p, 65, 557, "Du calcul sur papier à l’expérience", 16, True)
    for i, (n, title, detail) in enumerate(
        [
            (76, "Repérer les biais", "Revoir les moyennes puis tester une sélection."),
            (83, "Simuler", "Comparer les quatre nuages d’Anscombe."),
            (95, "Décider", "Chercher un effet de groupe."),
            (117, "Construire", "Reprendre le gradient et ajuster un poids."),
            (161, "Calculer l’attention", "Masquer le futur puis vérifier les poids."),
            (167, "Décoder", "Comparer le cache au recalcul complet."),
            (139, "Mesurer le coût", "Estimer les octets avant de mesurer."),
            (171, "Simuler le cache", "Tester le partage d’un préfixe commun."),
            (125, "Raisonner", "Décomposer une réponse."),
            (133, "Vérifier", "Chercher une objection."),
            (151, "Lire un article", "Interpréter une figure de calibration."),
            (145, "Se tester", "Défendre une décision sans aide."),
            (153, "Projet autonome", "Choisir un modèle et le tester sur une année."),
            (181, "Régression", "Rejouer les mesures avec et sans la pointe."),
            (185, "SVM", "Déplacer le plan et retrouver le cercle."),
        ]
    ):
        y = 576 + 11.6 * i
        line(p, 65, y, f"{PAGE[n]}   {title}", 10, True, target=n)
        line(p, 220, y, detail, 10.3)
    for x, label, n in [
        (65, "Démonstrations", 201),
        (220, "Consultation RAG", 225),
        (399, "Olympiades", 241),
    ]:
        line(p, x, 750, f"{PAGE[n]}   {label}", 10, True, target=n)
    for x, label, n in TRAFFIC_LINKS:
        line(p, max(65, x), 766, f"{PAGE[n]}   {label}", 10, True, target=n)


def outline(toc):
    titles = {n: s for _, s, n in toc}
    out = [[1, "Ouverture", 1], [2, titles[1], 1], [2, "Sommaire et parcours", 2]]
    for label, title, _, ns in PARTS:
        out.append([1, label + "   " + title, PAGE[ns[0]]])
        for n in ns:
            s = titles[n]
            if n in QUESTIONS:
                s = re.sub(r"^(\d+)\.", r"Q\1 ·", s)
            out.append([2, s, PAGE[n]])
    return out


def remap_text(p, n):
    """Réinscrire les références concernées, sans rasteriser les figures."""
    changes = []

    def change(chars, start, end, text, code=False):
        selected = chars[start:end]
        r = pdf.Rect(selected[0]["bbox"])
        for c in selected[1:]:
            r |= pdf.Rect(c["bbox"])
        # Un petit rectangle intérieur évite de toucher une ligne voisine.
        p.add_redact_annot(
            (r.x0 + 0.5, r.y0 + r.height * 0.4, r.x1 - 0.5, r.y0 + r.height * 0.6),
            fill=False,
        )
        if text:
            font = "hebo" if code or "Bold" in span["font"] else "helv"
            size = min(
                span["size"],
                (r.width + (2 if code else 0))
                / pdf.get_text_length(text, fontname=font, fontsize=1),
            )
            changes.append(
                (
                    (r.x0, selected[0]["origin"][1]),
                    text,
                    font,
                    size,
                    pdf.sRGB_to_pdf(span["color"]),
                )
            )

    count = 0
    for block in p.get_text("rawdict")["blocks"]:
        for row in block.get("lines", []):
            for span in row["spans"]:
                chars = span["chars"]
                s = "".join(c["c"] for c in chars).replace("\xa0", " ")
                x, y = span["origin"]
                if x > 500 and y > 790 and s.strip() == str(n):
                    change(chars, 0, len(chars), "")
                    count += 1
                if (
                    n in QUESTIONS
                    and 70 < y < 110
                    and s.startswith(str(QUESTIONS.index(n) + 1) + ".")
                ):
                    change(
                        chars,
                        0,
                        s.index(".") + 1,
                        "Q" + str(QUESTIONS.index(n) + 1),
                        True,
                    )
                if 95 <= n <= 116 and ".py " in s and s.endswith(str(n)):
                    change(chars, 0, len(s), s.rsplit(" ", 1)[0] + " " + str(PAGE[n]))
                    continue
                if n == 95 and s.endswith("pondération à la page"):
                    change(
                        chars,
                        0,
                        len(s),
                        f"Avant d'agréger, précisez le groupe de référence. Retrouvez la pondération à la page {PAGE[78]}.",
                    )
                    continue
                if n == 95 and s == "78.":
                    change(chars, 0, len(s), "")
                    continue
                if n >= 153 or n in (2, 68):
                    continue

                def convert(m):
                    return re.sub(r"\d+", lambda k: str(PAGE[int(k[0])]), m[0])

                revised = re.sub(
                    r"\b(?:pages?|p\.)\s*\d+(?:\s*(?:à|et)\s*\d+)?",
                    convert,
                    s,
                    flags=re.I,
                )
                if revised != s:
                    revised = revised.replace("’", "'").replace("\xad", "-")
                    assert all(ord(c) < 256 for c in revised), (n, s)
                    change(chars, 0, len(s), revised)
    if count != 1:
        raise ValueError((n, count))
    p.apply_redactions(images=0, graphics=0)
    for pos, text, font, size, color in changes:
        p.insert_text(pos, text, fontname=font, fontsize=size, color=color)


def arrange(d, toc, line, *, draw_header):
    saved = {}
    for n, p in enumerate(d, 1):
        saved[n] = p.get_links()
        assert not list(p.annots()) and not list(p.widgets())
        d.xref_set_key(p.xref, "Annots", "[]")
        p = d.reload_page(p)
        remap_text(p, n)
    d.set_toc([])
    current = list(range(1, len(d) + 1))
    for pos, source in enumerate(ORDER):
        idx = current.index(source)
        if idx != pos:
            d.move_page(idx, pos)
            current.insert(pos, current.pop(idx))
    d.set_toc(outline(toc), collapse=1)
    for i, p in enumerate(d, 1):
        n = ORDER[i - 1]
        # Le numéro imprimé est connu. Les liens restent à restaurer après le tracé.
        draw_header(p, i, n, saved[n])
        for q in saved[n]:
            if q["kind"] == pdf.LINK_GOTO:
                q["page"] = PAGE[q["page"] + 1] - 1
            if q.get("uri", "").endswith("Code_Based_Positioning_(SPS"):
                q["uri"] = q["uri"][:-4] + "%28SPS%29"
            q.pop("xref", None)
            q.pop("id", None)
            p.insert_link(q)
        line(p, 519, 809, str(i), 9, True)
        if n in QUESTIONS:
            question = QUESTIONS.index(n) + 1
            r = next(r for r in p.search_for(f"Q{question}") if r.y0 < 110)
            p.insert_link(
                dict(
                    kind=pdf.LINK_GOTO,
                    page=PAGE[61 if question <= 9 else 62] - 1,
                    to=pdf.Point(0, 0),
                    **{"from": r},
                )
            )
        if n == 66:
            target = next(q for q in saved[58] if "ENSI" in q.get("file", ""))
            p.insert_link(dict(target, **{"from": pdf.Rect(65, 756, 380, 774)}))
            line(
                p,
                65,
                769,
                "Ouvrir les sujets ENSI et leurs corrigés",
                10,
                True,
                color=(0, 0.39, 0.39),
            )
