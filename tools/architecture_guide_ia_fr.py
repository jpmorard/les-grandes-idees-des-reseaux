"""Ordre pédagogique de l'édition 2.0. Les identifiants sont les feuillets de la 1.27."""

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
        [59, 60, 145, 146, 147, 148, 149, 150, 153, 154, 155, 156],
    ],
    [
        "Annexes",
        "Corrigés et ressources",
        "Vérifier ses réponses et retrouver les sujets ENSI.",
        [157, 158, 159, 160, 61, 62, 63, 64, 65, 57, 67, 58, 68, 66],
    ],
]
ORDER = [1, 2] + [n for _, _, _, ns in PARTS for n in ns]
assert sorted(ORDER) == list(range(1, 181))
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


def plan(p, line, erase):
    for q in p.get_links():
        p.delete_link(q)
    erase(p, (30, 46, 560, 790))
    p.draw_rect((30, 46, 560, 790), color=None, fill=(1, 1, 1))
    line(p, 60, 78, "Quel chemin prendre ?", 23, True)
    line(
        p,
        60,
        102,
        "Choisissez une partie ou suivez l’un des trois parcours en bas de page.",
        11,
    )
    for i, (label, title, detail, ns) in enumerate(PARTS):
        y = 131 + i * 43
        line(p, 60, y, label + "   " + title, 13, True, target=ns[0])
        line(p, 451, y, f"p. {PAGE[ns[0]]} à {PAGE[ns[-1]]}", 10, True, target=ns[0])
        line(p, 60, y + 16, detail, 10.6)
    line(p, 60, 614, "Trois parcours à votre rythme", 16, True)
    for i, (label, goal, n) in enumerate(
        [
            (
                "Reprendre les bases",
                "I à III. Commencez par lire 2x comme deux fois x.",
                3,
            ),
            (
                "Analyser des données",
                "III à VI. Pourquoi deux modèles se trompent-ils ?",
                30,
            ),
            ("Lire un article d’IA", "V à IX. Testez votre lecture à la page 153.", 44),
        ]
    ):
        y = 639 + 22 * i
        line(p, 60, y, label, 11, True, target=n)
        line(p, 212, y, goal, 10.6)
    line(
        p,
        60,
        710,
        "Avant de commencer, calculez le carré de 3 et la moyenne de 2 et 6. Vous obtenez 9 et 4.",
        10.6,
    )
    line(
        p,
        60,
        727,
        "Sur papier, prédisez le résultat. Puis vérifiez-le dans l’atelier avant de lire la correction.",
        10.6,
    )
    line(
        p,
        60,
        744,
        "Cliquez sur le code Q1 à Q21 du titre pour ouvrir le corrigé, page 171 ou 172.",
        10.6,
    )
    line(
        p,
        60,
        759,
        "Vidéo de Céline De Luca sur l’apprentissage",
        9,
        True,
        target="https://www.youtube.com/watch?v=ZkvyauNjBHM",
    )
    for x, label, n in [
        (60, "Projet", 153),
        (140, "Réponses", 61),
        (238, "Collection", 58),
        (334, "AGILAB", 68),
        (427, "ENSI", 66),
    ]:
        line(p, x, 772, f"{label} · {PAGE[n]}", 10, True, target=n)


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
        ]
    ):
        y = 580 + 15 * i
        line(p, 65, y, f"{PAGE[n]}   {title}", 10, True, target=n)
        line(p, 220, y, detail, 10.3)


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


def arrange(d, toc, line):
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
