"""Composer le texte du guide pour un écran, en conservant la pagination du PDF.

Les supports Markdown donnent les formules et les illustrations d’origine.
Pour les leçons plus anciennes, on recompose seulement les blocs de prose
identifiables. Les autres zones restent des extraits de la page illustrée.
"""

import json
import re
import unicodedata

from pathlib import Path
from latex2mathml.converter import convert
import pymupdf as pdf

if __package__:
    from . import prerequis_chapitres_mathematiques_ia_fr as prerequis
else:
    import prerequis_chapitres_mathematiques_ia_fr as prerequis


def cle(texte):
    return re.sub("[^a-z0-9]", "", unicodedata.normalize("NFD", texte.lower()))


def nettoyer(texte):
    texte = " ".join(texte.replace("\xad", "-").split())
    return re.sub(r"(?<=\w)'(?=\w)", "’", texte)


def formule(expression):
    """MathML natif, lisible sans serveur ni bibliothèque JavaScript."""
    math = convert(expression, display="block")
    if "<merror" in math or "\\" in math:
        raise ValueError(f"Vérifier la formule {expression}")
    return math


def source_texte(livres, blocs):
    for bloc in blocs:
        if bloc.startswith("$$"):
            assert bloc.endswith("$$")
            yield ["math", formule(bloc[2:-2])]
        elif bloc.startswith("!["):
            m = re.fullmatch(r"!\[(.+)\]\(([\w-]+\.svg)\)", bloc)
            assert m and (livres / m[2]).is_file(), bloc
            yield ["svg", (Path("..") / m[2]).as_posix(), m[1]]
        elif bloc.startswith("["):
            # Les destinations sont celles de la page publiée, parfois plus récentes.
            continue
        elif bloc.startswith("## "):
            yield ["h", nettoyer(bloc[3:])]
        elif bloc.startswith("> "):
            yield ["note", nettoyer(bloc[2:])]
        elif bloc.startswith("- "):
            yield ["p", "• " + nettoyer(bloc[2:])]
        else:
            assert "\n" not in bloc and not bloc.startswith("#"), bloc
            yield ["p", nettoyer(bloc)]


def sources(livres, titres, cas):
    # Associer par titre, jamais par un décalage implicite des numéros imprimés.
    numeros = {cle(t): n for n, t in titres.items()}
    cours = {}
    plages = {
        *range(110, 116),
        *range(117, 121),
        *range(125, 135),
        *range(163, 221),
        *range(229, 281),
    }
    for f in sorted(livres.glob("*_fr.md")):
        texte = f.read_text(encoding="utf-8").strip()
        for section in re.split("^# ", texte, flags=re.M)[1:]:
            titre, _, corps = section.partition("\n")
            n = numeros.get(cle(titre))
            if n not in plages:
                continue
            assert n not in cours, (f, n)
            blocs = corps.strip().split("\n\n" if n >= 171 else "\n")
            cours[n] = list(source_texte(livres, [b for b in blocs if b.strip()]))
    assert cours.keys() == plages, plages - cours.keys()

    repertoire = livres / "index_symboles_et_references_mathematiques_ia_fr.json"
    ressources = json.loads(repertoire.read_text(encoding="utf-8"))
    for n, lignes in enumerate(ressources["symboles"], 221):
        cours[n] = [
            ["symbole", formule(expr), glose, cible] for expr, glose, cible in lignes
        ]
    for n, lignes in enumerate(ressources["references"], 226):
        cours[n] = [["ref", *ligne] for ligne in lignes]
    index = ressources["index"]
    termes = [ligne[0] for ligne in index]
    limites = (
        0,
        termes.index("Dualité"),
        termes.index("Moyenne harmonique"),
        len(index),
    )
    for n, (a, b) in enumerate(zip(limites, limites[1:]), 223):
        cours[n] = [["mot", *ligne] for ligne in index[a:b]]
    for i, (
        partie,
        cible,
        sujet,
        question,
        hypothese,
        essai,
        exemple,
        bilan,
    ) in enumerate(cas):
        cours.setdefault(282 + i // 2, []).extend(
            [
                ["h", f"{partie} · {sujet}"],
                ["p", question],
                ["p", essai],
                ["note", "**Hypothèse.** " + hypothese],
                ["p", "**Contre-exemple.** " + exemple],
                ["p", "**Ce qui reste.** " + bilan],
                ["lien", cible, "Revoir la leçon"],
            ]
        )
    return cours


def prose(bloc):
    """Écarter légendes internes, symboles isolés et colonnes qui se chevauchent."""
    x0, _, x1, _ = bloc["bbox"]
    lignes = bloc["lines"]
    s = lignes[0]["spans"][0]
    if not (57 <= x0 <= 75 and x1 < 552 and s["size"] >= 8.5):
        return None
    if (
        not s["font"].startswith(("DejaVuSans", "Helvetica", "Arial"))
        or s["color"] == 0
    ):
        return None
    if any(
        abs(ligne["bbox"][0] - x0) > 6 or ligne["dir"] != (1, 0) for ligne in lignes
    ):
        return None
    contenu = nettoyer(
        " ".join("".join(a["text"] for a in ligne["spans"]) for ligne in lignes)
    )
    if len(contenu) < 5 or "\ufffd" in contenu:
        return None
    gras = bool(s["flags"] & 16)
    if gras and s["size"] >= 12.5:
        return ["h", contenu]
    if s["size"] < 10:
        return ["legende", contenu]
    if x0 >= 73 and len(contenu) < 38:
        return None
    return ["note" if gras and x0 >= 68 else "p", contenu]


def extrait(pixels, haut, bas, blocs):
    """Borner le dessin par son encre, sans reconstruire une équation depuis l’OCR."""
    a, b = round(haut) + 1, round(bas) - 1
    if b - a < 5:
        return None
    encres = []
    for y in range(a, b):
        ligne = pixels[y]
        gauche = ligne.find(b"\1")
        if gauche != -1:
            encres.append((y, gauche, ligne.rfind(b"\1")))
    if not encres:
        return None
    # Écarter les franges isolées du texte voisin, à la limite du rectangle.
    if len(encres) > 3 and encres[0][0] == a and encres[1][0] > a + 4:
        encres.pop(0)
    if len(encres) > 3 and encres[-1][0] == b - 1 and encres[-2][0] < b - 5:
        encres.pop()
    y0, y1 = encres[0][0], encres[-1][0]
    if y1 - y0 < 4:
        return None
    x0 = max(0, min(r[1] for r in encres) - 5)
    x1 = min(len(pixels[0]), max(r[2] for r in encres) + 6)
    if x1 - x0 < 16:
        return None
    mots = [s for y, s in blocs if y0 - 2 <= y <= y1 + 2]
    texte = nettoyer(" ".join(mots))
    return ["visuel", x0, max(a, y0 - 4), x1, min(b, y1 + 5), texte]


def extraire(page):
    # Les dessins vectoriels, en particulier les formules en chemins, n’apparaissent
    # pas toujours dans get_text(). Lire aussi l’encre entre les paragraphes.
    blocs = sorted(page.get_text("dict", flags=0)["blocks"], key=lambda b: b["bbox"][1])
    debut = max(
        b["bbox"][3]
        for b in blocs
        if 45 < b["bbox"][1] < 109
        and any(s["size"] >= 16 for ligne in b["lines"] for s in ligne["spans"])
    )
    corps = [b for b in blocs if debut - 0.1 <= b["bbox"][1] < 789]
    pix = page.get_pixmap(colorspace=pdf.csGRAY, alpha=False)
    seuil = bytes(int(i < 182) for i in range(256))
    image = pix.samples.translate(seuil)
    pixels = [image[i : i + pix.width] for i in range(0, len(image), pix.width)]
    mots = [
        (
            (ligne["bbox"][1] + ligne["bbox"][3]) / 2,
            "".join(s["text"] for s in ligne["spans"]),
        )
        for b in corps
        for ligne in b["lines"]
    ]
    fin = debut
    for i, b in enumerate(corps):
        _, y, _, bas = b["bbox"]
        ligne = prose(b)
        if not ligne or y < fin - 1:
            continue
        if any(
            j != i and a["bbox"][1] < bas - 2 and a["bbox"][3] > y + 2
            for j, a in enumerate(corps)
        ):
            continue
        if visuel := extrait(pixels, fin, y, mots):
            yield visuel
        yield ligne
        fin = bas
    if visuel := extrait(pixels, fin, 788, mots):
        yield visuel


def composer(doc, livres, titres, cas):
    cours = sources(livres, titres, cas)
    parents = prerequis.read(livres)
    pages = {}
    for n, page in enumerate(doc, 1):
        if n == 2:
            continue  # Le sommaire web est composé à partir des entrées du catalogue.
        flux = cours[n] if n in cours else list(extraire(page))
        # Certaines lignes ont été composées séparément dans le document imprimé.
        groupes = []
        for bloc in flux:
            if (
                n not in cours
                and bloc[0] == "p"
                and groupes
                and groupes[-1][0] == "p"
                and bloc[1][0].islower()
                and groupes[-1][1][-1] not in ".?!:"
            ):
                groupes[-1][1] += " " + bloc[1]
            else:
                groupes.append(bloc)
        flux = groupes
        if n in (153, 154, 155):
            flux.insert(
                0,
                [
                    "h",
                    {
                        153: "Peut-on se fier à une confiance de 90 % ?",
                        154: "Corrigé et barème de lecture",
                        155: "Synthèse des 21 questions",
                    }[n],
                ],
            )
        assert flux, n
        pages[n] = {
            "flux": flux,
            "parents": list(parents[n].parents.items()) if n in parents else [],
        }
    return pages
