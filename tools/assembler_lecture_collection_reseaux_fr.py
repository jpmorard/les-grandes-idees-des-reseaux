"""Lecteur de la collection, à partir des six PDF et de leurs signets."""

from bisect import bisect_right
from io import BytesIO
from pathlib import Path
import hashlib
import json
import os
import tempfile
from xml.etree import ElementTree

import pymupdf as pdf
from PIL import Image, __version__ as version_pillow

if __package__:
    from . import composition_web_mathematiques_ia_fr as composition
else:
    import composition_web_mathematiques_ia_fr as composition

LIVRES = Path(__file__).resolve().parents[1] / "livres"
SORTIE = LIVRES / "lecture_collection_fr"
INVENTAIRE = "empreintes_lecture_collection_reseaux_fr.json"
IDENTIFIANTS = ("parcours", "idees", "reseaux", "ia", "ensi", "maths")
RENDU = f"PyMuPDF {pdf.VersionBind}, Pillow {version_pillow}, WebP 3x sans perte M4"


def sha(contenu):
    return hashlib.sha256(contenu).hexdigest()


def tableaux(blocs):
    """Regrouper uniquement les lignes à colonnes régulières et complètes.

    Les cellules peuvent occuper plusieurs lignes. Une fraction, une ligne
    incomplète ou une colonne ambiguë reste dans la zone illustrée d’origine.
    """
    groupes = []
    for bloc in blocs:
        y = bloc["bbox"][1]
        if not groupes or abs(y - groupes[-1][0]["bbox"][1]) > 1:
            groupes.append([])
        groupes[-1].append(bloc)
    resultat = []
    for groupe in groupes:
        lignes = [ligne for b in groupe for ligne in b["lines"]]
        haut = min(ligne["bbox"][1] for ligne in lignes)
        bas = max(ligne["bbox"][3] for ligne in lignes)
        colonnes = sorted({round(ligne["bbox"][0], 1) for ligne in lignes})
        n = len(colonnes)
        if (
            not 2 <= n <= 7
            or any(abs(x - 42.6 - 510.3 * i / n) > 1 for i, x in enumerate(colonnes))
            or any(
                not s["font"].startswith("LiberationSerif")
                or s["flags"] & 1
                or s["size"] < 8
                for ligne in lignes
                for s in ligne["spans"]
            )
            or any(
                ligne["bbox"][2] > ligne["bbox"][0] + 510.3 / n + 1 for ligne in lignes
            )
        ):
            resultat.extend(groupe)
            continue
        cellules = []
        for x in colonnes:
            case = [ligne for ligne in lignes if round(ligne["bbox"][0], 1) == x]
            cellules.append(
                composition.nettoyer(
                    " ".join(
                        "".join(s["text"] for s in ligne["spans"]) for ligne in case
                    )
                )
            )
        if not all(cellules):
            resultat.extend(groupe)
            continue
        if (
            resultat
            and "tableau" in resultat[-1]
            and len(resultat[-1]["tableau"][0]) == n
            and haut - resultat[-1]["bbox"][3] < 12
        ):
            resultat[-1]["bbox"][3] = bas
            resultat[-1]["tableau"].append(cellules)
        else:
            resultat.append({"bbox": [42.6, haut, 553, bas], "tableau": [cellules]})
    return resultat


def blocs_livre(page):
    """Séparer la prose, le code et les listes des tableaux, dessins et équations."""
    corps = [
        b for b in page.get_text("dict", flags=0)["blocks"] if 38 < b["bbox"][1] < 801
    ]
    corps.sort(key=lambda b: b["bbox"][1])
    mots = [
        (
            (ligne["bbox"][1] + ligne["bbox"][3]) / 2,
            "".join(s["text"] for s in ligne["spans"]),
        )
        for b in corps
        for ligne in b["lines"]
    ]
    pix = page.get_pixmap(colorspace=pdf.csGRAY, alpha=False)
    image = pix.samples.translate(bytes(int(i < 182) for i in range(256)))
    pixels = [image[i : i + pix.width] for i in range(0, len(image), pix.width)]
    fin = 38
    flux = []
    corps = tableaux(corps)
    for i, b in enumerate(corps):
        x, y, _, bas = b["bbox"]
        if not (40 <= x <= 81) or y < fin - 1:
            continue
        if any(
            j != i and a["bbox"][1] < bas - 1 and a["bbox"][3] > y + 1
            for j, a in enumerate(corps)
        ):
            continue
        if "tableau" in b:
            if zone := composition.extrait(pixels, fin, y, mots):
                flux.append(zone)
            flux.append(["tableau", b["tableau"]])
            fin = bas
            continue
        lignes = b["lines"]
        spans = [s for ligne in lignes for s in ligne["spans"] if s["text"].strip()]
        if not spans:
            continue
        premier = spans[0]
        police = premier["font"]
        puce = police == "OpenSymbol" or premier["text"].strip() in {"•", "–", "▪"}
        if not police.startswith(
            (
                "LiberationSerif",
                "LinuxLibertine",
                "LiberationMono",
                "OpenSymbol",
                "Times",
            )
        ):
            continue
        if not puce and any(abs(ligne["bbox"][0] - x) > 15 for ligne in lignes):
            continue
        # Un exposant ou une formule composée en plusieurs corps doit rester intact.
        if any(
            s["size"] < 8
            or s["flags"] & 1
            or s["font"].startswith(("OpenSymbol", "Symbol"))
            for s in spans[int(puce) :]
        ):
            continue
        morceaux = ["".join(s["text"] for s in ligne["spans"]) for ligne in lignes]
        texte = composition.nettoyer(" ".join(morceaux))
        if not texte or any("\ue000" <= c <= "\uf8ff" for c in texte[1:]):
            continue
        if puce:
            texte = texte[1:].lstrip()
            if not texte:
                continue
            type_bloc = "li"
        elif police.startswith("LiberationMono"):
            type_bloc = "code"
            texte = "\n".join(morceaux)
        elif police.startswith("LinuxLibertine") or premier["color"] in (
            0x1F6F8B,
            0x145374,
        ):
            type_bloc = "h"
        elif "Italic" in police and len(spans) == 1:
            type_bloc = "legende"
        else:
            type_bloc = "p"
        if zone := composition.extrait(pixels, fin, y, mots):
            flux.append(zone)
        if type_bloc == "code" and flux and flux[-1][0] == "code":
            flux[-1][1] += "\n" + texte
        else:
            flux.append([type_bloc, texte])
        fin = bas
    if zone := composition.extrait(pixels, fin, 801, mots):
        flux.append(zone)
    return flux or [["visuel", 36, 40, 562, 799, ""]]


def bloc_svg(figure):
    source = LIVRES / figure["path"]
    raw = source.read_bytes()
    assert sha(raw) == figure["sha256"]
    svg = ElementTree.fromstring(raw)
    titre = svg.findtext("{http://www.w3.org/2000/svg}title")
    description = svg.findtext("{http://www.w3.org/2000/svg}desc")
    assert titre and description, source
    return [
        "svg",
        (Path("..") / source.name).as_posix(),
        description.strip(),
        titre.strip(),
    ]


def illustrations_guide(doc, livre, pages):
    """Retrouver les 20 dessins vectoriels inclus dans des extraits de page.

    Les 69 autres sont déjà dans le flux Markdown. Les deux compléments
    historiques ont leur propre entrée dans le catalogue.
    """
    planches = [*livre["figures_svg"]]
    for cle in ("supplement", "figure_supplement"):
        info = livre[cle]
        planches.append(dict(info["figure"], page=info["page"]))
    for figure in planches:
        n = figure["page"]
        flux = pages[n - 1]["flux"]
        bloc = bloc_svg(figure)
        existant = next((b for b in flux if b[:2] == bloc[:2]), None)
        if existant:
            existant[:] = bloc
            continue
        page = doc[n - 1]
        cadres = sorted(
            (
                pdf.Rect(box) * page.transformation_matrix
                for _, _, parent, box in page.get_xobjects()
                if not parent
                and pdf.Rect(box).width > 450
                and pdf.Rect(box).height > 48
            ),
            key=lambda r: r.y0,
        )
        rang = sum(b[0] == "svg" for b in flux)
        cadre = cadres[rang]
        (ancien,) = [
            b
            for b in flux
            if b[0] == "visuel" and b[2] < (cadre.y0 + cadre.y1) / 2 < b[4]
        ]
        i = flux.index(ancien)
        elements = []
        # Certains encadrés de notation précèdent immédiatement le tracé.
        if ancien[2] < cadre.y0 - 12:
            zone = pdf.Rect(0, ancien[2], page.rect.width, cadre.y0)
            note = composition.nettoyer(page.get_text(clip=zone))
            assert note.startswith("Notation"), (n, note)
            elements.append(["note", note])
        assert ancien[4] <= cadre.y1 + 12, (n, ancien, cadre)
        flux[i : i + 1] = [*elements, bloc]
    assert sum(b[0] == "svg" for p in pages for b in p.get("flux", [])) == len(planches)


def complement(page, figure):
    """Conserver les paragraphes, les attributions et les renvois autour du SVG."""
    (cadre,) = [
        pdf.Rect(box) * page.transformation_matrix
        for _, _, parent, box in page.get_xobjects()
        if not parent
    ]
    avant, apres = [], []
    for _, y, _, bas, texte, *_ in page.get_text("blocks", sort=True):
        if y < 100 or bas > 799:
            continue
        contenu = composition.nettoyer(texte)
        if bas < cadre.y0:
            avant.append(["p", contenu])
        elif y > cadre.y1:
            style = "h" if not apres else "legende" if bas - y < 14 else "p"
            apres.append([style, contenu])
    assert avant and apres
    return [*avant, bloc_svg(figure), *apres]


def sequences(livre, sorties):
    """Une image indépendante par étape, lisible sans serveur et sans lecture forcée."""
    films = []
    for item in livre["animations_gif"]:
        source = LIVRES / item["path"]
        assert sha(source.read_bytes()) == item["sha256"]
        images = []
        with Image.open(source) as gif:
            for i in range(gif.n_frames):
                gif.seek(i)
                nom = f"pages/{source.stem}_etape_{i + 1:02}.webp"
                buf = BytesIO()
                gif.convert("RGB").save(buf, "WEBP", lossless=True, method=4)
                sorties[nom] = buf.getvalue()
                images.append([nom, gif.info["duration"]])
        films.append(dict(gif=(Path("..") / source.name).as_posix(), images=images))
    return films


def volume(doc, meta, ident, fichiers):
    signets = [(niveau, composition.nettoyer(t), n) for niveau, t, n in doc.get_toc()]
    parties = {1: "Couverture", **{n: t for niveau, t, n in signets if niveau == 1}}
    debuts = sorted(parties)
    pages = []
    titre = meta["title"]
    for n, p in enumerate(doc, 1):
        depart = debuts[bisect_right(debuts, n) - 1]
        entrees = [(niveau, t) for niveau, t, z in signets if z == n]
        if entrees:
            titre = min(entrees, key=lambda entree: entree[0])[1]
        flux = [] if n == 1 else blocs_livre(p)
        if (
            flux
            and flux[0][0] == "h"
            and composition.cle(flux[0][1]) == composition.cle(titre)
        ):
            flux = flux[1:] or flux
        extra = meta.get("figure_supplement")
        if extra and n == extra.get("pdf_page"):
            flux = complement(p, extra["figure"])
        pied = p.get_textbox(pdf.Rect(0, 800, p.rect.width, p.rect.height))
        folio = next((int(s) for s in pied.splitlines() if s.strip().isdecimal()), None)
        zones = []
        texte_page = p.get_textpage()
        for annotation in p.get_links():
            r = annotation["from"] & p.rect
            if annotation["kind"] in (pdf.LINK_GOTO, pdf.LINK_GOTOR):
                dest = fichiers[annotation["file"]] if "file" in annotation else ident
                cible = annotation["page"] + 1
                url = f"#v={dest}&p={cible}"
            else:
                url = annotation["uri"]
                assert url.startswith(("https://", "http://")), url
            assert not r.is_empty
            label = composition.nettoyer(
                p.get_textbox(r + (-1, -1, 1, 1), textpage=texte_page)
            )
            if not label:
                label = url.split("/")[2] if url.startswith("http") else f"Page {cible}"
            cadre = [
                round(100 * v / mesure, 4)
                for v, mesure in zip(
                    (r.x0, r.y0, r.width, r.height),
                    (p.rect.width, p.rect.height) * 2,
                    strict=True,
                )
            ]
            zones.append([url, label[:125], *cadre])
        texte = composition.nettoyer(texte_page.extractText())
        pages.append(
            dict(
                n=n,
                t=titre,
                part=depart,
                folio=folio,
                txt=texte,
                flux=flux,
                liens=zones,
                image=f"pages/{ident}_reseaux_fr_p{n:03}.webp",
            )
        )
    return dict(pages=pages, parties=parties, sections=signets)


def raster(page):
    pix = page.get_pixmap(matrix=pdf.Matrix(3, 3), alpha=False)
    buf = BytesIO()
    Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(
        buf, "WEBP", lossless=True, method=4
    )
    return buf.getvalue()


def etat():
    if SORTIE.is_symlink() or any((SORTIE / nom).is_symlink() for nom in ("pages", "schemas")):
        raise ValueError("Le dossier de lecture doit être un dossier local.")
    return {
        f.relative_to(SORTIE).as_posix(): sha(f.read_bytes())
        for f in SORTIE.rglob("*")
        if f.is_file() and f.name != ".DS_Store"
    }


def lectures_illustrees(volumes, sorties):
    """Lier les questions à leur dessin et vérifier les extraits avant publication."""
    guides = json.loads((LIVRES / "raisonner_avec_les_illustrations_fr.json").read_text(encoding="utf-8"))
    extraits = json.loads((LIVRES / "lectures_des_schemas_integres_fr.json").read_text(encoding="utf-8"))
    if __package__:
        from .petits_schemas_raisonnement_fr import planches
        from .planches_raisonnement_collection_fr import planches as demonstrations
    else:
        from petits_schemas_raisonnement_fr import planches
        from planches_raisonnement_collection_fr import planches as demonstrations

    emplacements = {}
    ajouts = {}
    grands = set()
    for ident, numero, indice, nom, guide, contenu, *ancrage in (*demonstrations(), *planches()):
        page = volumes[ident]["pages"][numero - 1]
        assert nom not in guides and nom not in ajouts and "schema" not in page
        assert page["n"] == numero and 0 <= indice < len(page["flux"])
        chemin = "schemas/" + nom
        description = ElementTree.fromstring(contenu).findtext("{*}desc")
        sorties[chemin] = contenu
        page["schema"] = dict(apres=indice, chemin=chemin, description=description)
        if ancrage:
            if ancrage[0] not in page["flux"][indice][-1]:
                raise ValueError(f"Vérifier l’ancrage de {nom} dans {ident} p. {numero}")
            page["schema"]["detaille"] = True
            grands.add(nom)
        emplacements[nom] = (ident, numero, chemin, description)
        ajouts[nom] = guide
    guides = {**ajouts, **guides}
    for ident, volume in volumes.items():
        for page in volume["pages"]:
            for bloc in page.get("flux", []):
                if bloc[0] == "svg":
                    nom = Path(bloc[1]).name
                    assert nom not in emplacements and nom in guides
                    emplacements[nom] = (ident, page["n"], bloc[1], bloc[2])
        for cle, fiche in extraits[ident].items():
            numero, indice = map(int, cle.split("."))
            page = volume["pages"][numero - 1]
            bloc = page["flux"][indice]
            empreinte = sha(json.dumps(bloc, ensure_ascii=False).encode())[:16]
            if bloc[0] != "visuel" or empreinte != fiche["empreinte"]:
                raise ValueError(f"Vérifier le schéma {ident} p. {numero}, bloc {indice}")
            page.setdefault("lectures", {})[indice] = {
                k: fiche[k] for k in ("question", "raisonnement")
            }
    for film, numero in zip(volumes["maths"]["animations"], (176, 239, 40, 259), strict=True):
        nom = Path(film["gif"]).name
        film["page"] = numero
        emplacements[nom] = ("maths", numero, film["images"][-1][0], guides[nom]["raisonnement"])
    for source in [*LIVRES.glob("*.svg"), *(LIVRES.parent / "assets").glob("*.svg"), LIVRES.parent / "cover.svg"]:
        if source.name not in emplacements:
            chemin = Path(os.path.relpath(source, SORTIE)).as_posix()
            description = ElementTree.parse(source).findtext("{*}desc")
            emplacements[source.name] = (None, None, chemin, description)
    assert set(emplacements) == set(guides)
    volumes["maths"]["lectures"] = guides
    return cahier_illustre(guides, emplacements, grands)


def cahier_illustre(guides, emplacements, grands):
    """Un cahier imprimable avec renvois aux pages illustrées."""
    from html import escape

    def texte(s):
        return escape(s).replace(" ?", " ?").replace(" %", " %")

    groupes = {}
    theme = "Raisonnements en images"
    for nom, guide in guides.items():
        ident, numero, chemin, description = emplacements[nom]
        if nom in grands:
            titre = theme
        elif chemin.startswith("schemas/"):
            titre = "Petits schémas des six volumes"
        elif nom.endswith(".gif"):
            titre = "Expériences animées"
        elif not ident:
            titre = "Cartes de la collection"
        elif ident != "maths":
            titre = "Réseaux et décisions"
        elif nom.startswith("transformer_"):
            titre = "Attention et mémoire"
        elif numero < 42:
            titre = "Calcul et géométrie"
        elif numero < 110:
            titre = "Probabilités et apprentissage"
        elif numero < 171:
            titre = "Modèles et prévisions"
        elif numero < 191:
            titre = "Expériences de réseau"
        elif numero < 231:
            titre = "Outils et preuves"
        else:
            titre = "Défis et prolongements"
        renvoi = ""
        if ident:
            volume = {
                "maths": "Mathématiques de l’IA", "ia": "IA pour les réseaux",
                "reseaux": "Réseaux", "parcours": "Parcours d’un ingénieur",
                "idees": "Treize idées", "ensi": "Mathématiques ENSI",
            }[ident]
            libelle = "Voir l’animation" if nom.endswith(".gif") else volume
            renvoi = f'<a href="index.html#v={ident}&amp;p={numero}">{libelle} · p. {numero} ↗</a>'
        langue = ' lang="en"' if nom.endswith("_en.svg") else ""
        style = ' class="bref"' if chemin.startswith("schemas/") and nom not in grands else ""
        article = (
            f'<article id="{Path(nom).stem}"{style}><h3>{texte(guide["question"])}</h3>'
            f'<a href="{escape(chemin)}"><img{langue} src="{escape(chemin)}" alt="{texte(description)}"></a>'
            f'<details><summary>Voir le raisonnement</summary><p>{texte(guide["raisonnement"])}</p>'
            f'<p>{texte(guide["prolongement"])}</p></details>{renvoi}</article>'
        )
        groupes.setdefault(titre, []).append((numero or 0, article))
    sections, liens = [], []
    # Préserver les anciens favoris #theme1, #theme2… et l’ordre des volumes.
    i = 0
    for titre, lignes in groupes.items():
        if titre == theme:
            ancre = "raisonnements"
        else:
            i += 1
            ancre = f"theme{i}"
            lignes.sort(key=lambda ligne: ligne[0])
        liens.append(f'<a href="#{ancre}">{titre} · {len(lignes)}</a>')
        contenu = "".join(article for _, article in lignes)
        sections.append(f'<section id="{ancre}"><h2>{titre}</h2>{contenu}<a href="#debut">Retour aux thèmes ↑</a></section>')
    modele = Path(__file__).with_name("raisonner_avec_les_illustrations_fr_modele.html").read_text(encoding="utf-8")
    return (modele.replace("__NOMBRE__", str(len(guides)))
            .replace("__THEMES__", "".join(liens))
            .replace("__SECTIONS__", "".join(sections))).encode()


def construire(livres, guide, modele, ecrire=False, recalcul=False):
    ancien = etat()
    info = {}
    if ancien:
        info = json.loads((SORTIE / INVENTAIRE).read_text(encoding="utf-8"))
        if info["fichiers"] != {f: h for f, h in ancien.items() if f != INVENTAIRE}:
            raise ValueError("Modification manuelle de la lecture de la collection.")
    volumes = {}
    fichiers = {
        livre["pdf"]: ident for ident, livre in zip(IDENTIFIANTS, livres, strict=True)
    }
    assert guide["sha256"] == livres[-1]["sha256"]
    sorties = {}
    sources = {}
    for livre, ident in zip(livres, IDENTIFIANTS, strict=True):
        fichier = livre["pdf"]
        chemin = LIVRES / fichier
        sources[ident] = sha(chemin.read_bytes())
        assert sources[ident] == livre["sha256"], fichier
        if ident == "maths":
            v = guide
            v["animations"] = sequences(livre, sorties)
            with pdf.open(chemin) as doc:
                illustrations_guide(doc, livre, v["pages"])
            for fiche in v["pages"]:
                fiche["image"] = (
                    Path("..") / "lecture_mathematiques_ia_fr" / fiche["image"]
                ).as_posix()
        else:
            cache = (
                not recalcul
                and info.get("pdf", {}).get(ident) == sources[ident]
                and info.get("rendu") == RENDU
            )
            with pdf.open(chemin) as doc:
                v = volume(doc, livre, ident, fichiers)
                for page, fiche in zip(doc, v["pages"], strict=True):
                    nom = fiche["image"]
                    sorties[nom] = (
                        (SORTIE / nom).read_bytes()
                        if cache and nom in ancien
                        else raster(page)
                    )
        assert len(v["pages"]) == livre["pages"]
        v.update(
            id=ident,
            titre=livre["title"],
            public=livre["public"],
            couverture=(Path("..") / livre["preview"]["path"]).as_posix(),
            pdf=(Path("..") / fichier).as_posix(),
            sha256=livre["sha256"],
        )
        volumes[ident] = v
        print(ident, len(v["pages"]), "pages", flush=True)
    sorties["raisonner_avec_les_illustrations_fr.html"] = lectures_illustrees(volumes, sorties)
    data = json.dumps(volumes, ensure_ascii=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    assert modele.count("__DONNEES__") == 1
    sorties["index.html"] = modele.replace("__DONNEES__", data).encode()
    empreintes = {f: sha(b) for f, b in sorted(sorties.items())}
    sorties[INVENTAIRE] = (
        json.dumps(
            dict(pdf=sources, rendu=RENDU, fichiers=empreintes),
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    ).encode()
    differences = [f for f, b in sorties.items() if sha(b) != ancien.get(f)]
    if set(ancien) - set(sorties):
        raise ValueError("Des fichiers du lecteur ne sont plus référencés.")
    if differences:
        if not ecrire:
            raise ValueError(
                f"{len(differences)} fichiers à actualiser dans la collection"
            )
        with tempfile.TemporaryDirectory(
            dir=LIVRES, prefix=".lecture-collection-"
        ) as rep:
            zone = Path(rep) / SORTIE.name
            for f in differences:
                cible = zone / f
                cible.parent.mkdir(parents=True, exist_ok=True)
                cible.write_bytes(sorties[f])
            if etat() != ancien or any(
                sha((LIVRES / f).read_bytes()) != sources[k]
                for f, k in fichiers.items()
            ):
                raise RuntimeError(
                    "Les fichiers ont changé pendant le rendu de la collection."
                )
            if not SORTIE.exists():
                os.rename(zone, SORTIE)
            else:
                for dossier in ("pages", "schemas"):
                    (SORTIE / dossier).mkdir(exist_ok=True)
                for f in differences:
                    os.replace(zone / f, SORTIE / f)
    assert etat() == {nom: sha(b) for nom, b in sorties.items()}
    print("Lecture de la collection :", len(differences), "fichiers actualisés.")
