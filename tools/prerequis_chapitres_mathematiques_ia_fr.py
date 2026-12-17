"""Arbres de prérequis du guide. Les numéros du CSV sont les pages imprimées."""

import csv
from dataclasses import dataclass

import pymupdf as pdf

SOURCE = "prerequis_chapitres_mathematiques_ia_fr.csv"
PREVIEW = "prerequis_chapitres_mathematiques_ia_fr_apercu_regression.png"
# Les corrigés, index, références et annexes restent des pages de consultation.
PAGES = (
    *range(3, 154),
    *range(155, 167),
    *range(171, 220),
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
)
COLOURS = {
    "Calcul": (0.02, 0.38, 0.37),
    "Représentation": (0.11, 0.32, 0.54),
    "Variations": (0.58, 0.27, 0.06),
    "Incertitude": (0.34, 0.24, 0.52),
    "Raisonnement": (0.24, 0.37, 0.13),
}
INK = (0.08, 0.19, 0.27)
TEAL = (0, 0.36, 0.39)
BRANCH = (0.27, 0.51, 0.53)
BOLD = pdf.Font(fontname="hebo")
# Ces renvois complémentaires figuraient déjà au-dessus du titre.
FORWARD = {36: 37, 38: 40}


@dataclass(frozen=True)
class Lesson:
    domain: str
    parents: dict[int, str]


def read(books):
    rows = {}
    with (books / SOURCE).open(encoding="utf-8", newline="") as stream:
        for record in csv.DictReader(stream):
            n = int(record["page"])
            domain = record["domaine"]
            assert n not in rows and domain in COLOURS and None not in record, n
            # Une même page peut servir à revoir deux gestes différents.
            parents = {}
            for j in (1, 2, 3):
                dest = record[f"page_{j}"]
                skill = record[f"action_{j}"].strip()
                assert bool(dest) == bool(skill), (n, j)
                if dest:
                    target = int(dest)
                    assert target in rows and target < n and target not in parents, (
                        n,
                        target,
                    )
                    parents[target] = skill
            assert (not parents) == (n == 3), n
            rows[n] = Lesson(domain, parents)
    assert tuple(rows) == PAGES
    return rows


def label(page, x, y, value, size, colour, space, *, right=False):
    clean = value.replace("’", "'")
    assert all(ord(c) < 256 for c in clean), clean
    unit = BOLD.text_length(clean, fontsize=1)
    size = min(size, space / unit)
    assert size >= 7.5, (page.number + 1, clean, size)
    left = x - unit * size if right else x
    page.insert_text((left, y), clean, fontname="hebo", fontsize=size, color=colour)
    return pdf.Rect(left, y - size - 1, left + unit * size, y + 2)


def boxes(n, count):
    x = 65 if n >= 191 else 60
    gap = 10
    width = min((595 - 2 * x - gap * (count - 1)) / count, 193 if count == 2 else 215)
    start = (595 - count * width - gap * (count - 1)) / 2
    for i in range(count):
        left = start + i * (width + gap)
        yield pdf.Rect(left, 21, left + width, 47)


def card(p, box, domain, skill, target=None):
    colour = COLOURS[domain] if target else TEAL
    light = tuple(0.935 + 0.065 * c for c in colour)
    edge = tuple(0.70 + 0.30 * c for c in colour)
    p.draw_rect(box, radius=0.16, color=edge, fill=light, width=0.5)
    x = box.x0 + 8
    label(p, x, 31, domain.upper(), 7.7, colour, box.width - 50)
    label(p, x, 42, skill, 10, INK, box.width - 16)
    if target:
        ref = label(p, box.x1 - 8, 31, f"p. {target}", 8.6, colour, 35, right=True)
        p.draw_line(ref.bl, ref.br, color=colour, width=0.4)
        p.insert_link(
            {
                "kind": pdf.LINK_GOTO,
                "from": box,
                "page": target - 1,
                "to": pdf.Point(0, 0),
            }
        )


def branches(p, nodes):
    centres = [(r.x0 + r.x1) / 2 for r in nodes]
    mid = 297.5
    for x in centres:
        if abs(x - mid) < 1:
            continue
        step = 3 if x < mid else -3
        p.draw_bezier(
            (x, 47), (x, 50), (x, 51.5), (x + step, 51.5), color=BRANCH, width=0.85
        )
        p.draw_line((x + step, 51.5), (mid, 51.5), color=BRANCH, width=0.85)
    p.draw_line(
        (mid, 47 if len(nodes) != 2 else 51.5), (mid, 55), color=BRANCH, width=0.9
    )
    p.draw_circle((mid, 55), 1.85, color=None, fill=TEAL)


def heading(p, n, section, links):
    # Sauvegarder les intitulés locaux et les deux liens avant le déplacement.
    clip = pdf.Rect(25, 4, 570, 64 if n in FORWARD else 52)
    words = p.get_text("words", clip=clip, sort=True)
    old = " ".join(w[4] for w in words if w[1] < 40)
    assert old, (n, words)
    roman, part = section
    if "COMPAGNON DE REPRISE" in old:
        old = f"{roman}  /  {part.upper()}"
    elif not old.startswith(roman + " /"):
        old = f"{roman}  /  {old}"
    p.add_redact_annot(clip, fill=False)
    p.apply_redactions(images=0, graphics=1)
    x = 65 if n >= 191 else 60
    title = label(p, x, 16, old, 8.7, TEAL, 350)
    if n in FORWARD:
        caption = " ".join(w[4] for w in words if w[1] >= 40)
        (link,) = [q for q in links if q["from"].y0 < 64]
        assert caption and link["kind"] == pdf.LINK_GOTO
        link["from"] = label(
            p, title.x1 + 14, 16, caption, 8, TEAL, 437 - title.x1 - 14
        )
        rect = link["from"]
        p.draw_line(rect.bl, rect.br, color=BRANCH, width=0.45)
    tag = "POINT DE DÉPART" if n == 3 else "PRÉREQUIS"
    label(p, 595 - x, 16, tag, 8.3, INK, 95, right=True)


def renderer(books, parts):
    rows = read(books)
    sections = {n: (roman, title) for roman, title, _, pages in parts for n in pages}

    def draw(page, number, source, links):
        if number not in rows:
            return
        heading(page, number, sections[source], links)
        targets = rows[number].parents
        if not targets:
            # La première page donne un exemple sans renvoyer en avant.
            steps = (
                ("Entrée", "x = 3"),
                ("Double", "2x = 6"),
                ("Sortie", "2x + 1 = 7"),
            )
            nodes = list(boxes(number, 3))
            for box, (domain, skill) in zip(nodes, steps, strict=True):
                card(page, box, domain, skill)
            for box in nodes[:-1]:
                x = box.x1
                page.draw_line((x, 34), (x + 8, 34), color=TEAL, width=0.9)
                page.draw_polyline(
                    [(x + 5, 31.5), (x + 8, 34), (x + 5, 36.5)], color=TEAL, width=0.9
                )
            return
        nodes = list(boxes(number, len(targets)))
        branches(page, nodes)
        for box, target in zip(nodes, targets, strict=True):
            card(page, box, rows[target].domain, targets[target], target)

    return draw


def validate(doc, books):
    rows = read(books)
    for n, lesson in rows.items():
        p = doc[n - 1]
        links = [q for q in p.get_links() if q["from"].y0 < 57]
        assert len(links) == len(lesson.parents) + (n in FORWARD), (n, links)
        if n in FORWARD:
            assert any(q.get("page") == FORWARD[n] - 1 for q in links)
        title = p.get_text(clip=pdf.Rect(0, 0, 595, 20))
        assert ("POINT DE DÉPART" if n == 3 else "PRÉREQUIS") in title, n
        if not lesson.parents:
            continue
        for rect, target in zip(
            boxes(n, len(lesson.parents)), lesson.parents, strict=True
        ):
            (link,) = [q for q in links if q["from"].intersects(rect)]
            assert link["kind"] == pdf.LINK_GOTO and link["page"] == target - 1, n
            assert max(abs(j - k) for j, k in zip(link["from"], rect)) < 0.1
            text = " ".join(p.get_text(clip=rect).split())
            for value in (
                rows[target].domain.upper(),
                lesson.parents[target].replace("’", "'"),
                f"p. {target}",
            ):
                assert value in text, (n, value, text)
