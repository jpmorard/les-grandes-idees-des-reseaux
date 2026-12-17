"""Construire le lecteur autonome et les cahiers Markdown à partir du même PDF."""

import argparse
import hashlib
import html
from io import BytesIO
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import unquote
from xml.etree import ElementTree

import pymupdf as pdf
from PIL import Image, __version__ as version_pillow

if __package__:
    from . import assembler_lecture_collection_reseaux_fr as collection
    from . import composition_web_mathematiques_ia_fr as composition
    from . import atlas_erreurs_et_cartes_de_revision_mathematiques_ia_fr as atlas
    from .verifier_liens_pdf_collection import BASE
else:
    import assembler_lecture_collection_reseaux_fr as collection
    import composition_web_mathematiques_ia_fr as composition
    import atlas_erreurs_et_cartes_de_revision_mathematiques_ia_fr as atlas
    from verifier_liens_pdf_collection import BASE

DOSSIER = Path(__file__).resolve().parent
LIVRES = DOSSIER.parent / "livres"
SORTIE = LIVRES / "lecture_mathematiques_ia_fr"
RESSOURCES = Path(os.path.relpath(LIVRES, SORTIE)).as_posix() + "/"
MODELE = DOSSIER / "lecteur_mathematiques_ia_fr_modele.html"
PUBLICATION = LIVRES / "les_grandes_idees_des_reseaux_publication_fr.json"
GUIDE = "Lire_les_mathematiques_de_l_IA_Notations_et_premiers_articles_fr.pdf"
INVENTAIRE = "empreintes_lecture_mathematiques_ia_fr.json"
GITHUB = "https://github.com/jpmorard/les-grandes-idees-des-reseaux/blob/main/livres/"
RENDU = f"PyMuPDF {pdf.VersionBind}, Pillow {version_pillow}, WebP 2x Q87 M3"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def propre(s):
    return " ".join(s.replace("\xad", "-").split())


def vignette(n):
    return f"pages/mathematiques_ia_fr_p{n:03}.webp"


def cahier(n):
    debut = (n - 1) // 10 * 10 + 1
    return f"mathematiques_ia_fr_p{debut:03}_a_{debut + 9:03}.md"


def destination(n):
    return f"{cahier(n)}#page-{n}"


def raster(page):
    pix = page.get_pixmap(matrix=pdf.Matrix(2, 2), alpha=False)
    buf = BytesIO()
    Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(
        buf, "WEBP", quality=87, method=3
    )
    return buf.getvalue()


def liens(page, titres):
    """Reporter les rectangles du PDF en pourcentage pour toutes les tailles d’écran."""
    resultat = []
    for q in page.get_links():
        r = q["from"] & page.rect
        assert not r.is_empty
        if q["kind"] == pdf.LINK_GOTO:
            cible = q["page"] + 1
            url = f"#p={cible}"
            titre = f"Page {cible} · {titres[cible]}"
        else:
            if "file" in q:
                fichier = q["file"]
                assert Path(fichier).name == fichier and (LIVRES / fichier).is_file()
                url = f"{RESSOURCES}{fichier}#page={q['page'] + 1}"
            else:
                url = q["uri"]
                assert url.startswith(("https://", "http://")), url
                if url.startswith(GITHUB):
                    cible = unquote(url[len(GITHUB) :].split("#")[0])
                    assert Path(cible).name == cible and (LIVRES / cible).is_file(), (
                        cible
                    )
                    url = RESSOURCES + url[len(GITHUB) :]
            titre = (
                propre(page.get_textbox(r + (-1, -3, 5, 2)).partition("\n")[0]) or url
            )
        cadre = [
            round(100 * v / mesure, 4)
            for v, mesure in zip(
                (r.x0, r.y0, r.width, r.height),
                (page.rect.width, page.rect.height) * 2,
                strict=True,
            )
        ]
        resultat.append([url, titre[:130], *cadre])
    return resultat


def contenu(doc, livre):
    titres = {n: propre(t) for niveau, t, n in doc.get_toc() if niveau == 2}
    parties = {n: propre(t) for niveau, t, n in doc.get_toc() if niveau == 1}
    assert set(titres) == set(range(1, len(doc) + 1)) and 1 in parties
    cas, questions = atlas.donnees(LIVRES)
    ecran = composition.composer(doc, LIVRES, titres, cas)
    figures = {}
    for planche, (feuillet, nom, source, titre, note, url) in enumerate(atlas.PLANCHES):
        svg = doc.embfile_get(nom)
        assert svg == (LIVRES / nom).read_bytes()
        desc = ElementTree.fromstring(svg).findtext("{http://www.w3.org/2000/svg}desc")
        assert desc
        n = next(fig["page"] for fig in livre["figures_svg"] if fig["path"] == nom)
        figures[source] = dict(
            id=planche,
            planche=n,
            nom=nom,
            titre=titre,
            note=note,
            url=url,
            desc=desc,
            chemin=RESSOURCES + nom,
        )
    pages = []
    for n, p in enumerate(doc, 1):
        if n in parties:
            partie = n
        titre = titres[n]
        zones = liens(p, titres)
        aides = {}

        def renvoi(libelle, cible):
            assert cible in titres
            aides[libelle] = f"#p={cible}"

        if 229 <= n <= 280 or n in (153, 154, 219, 220):
            if n % 2:
                renvoi("Voir le corrigé", n + 1)
            else:
                renvoi("Revoir l’énoncé", n - 1)
        if match := re.match(r"Q(\d+)\b", titre):
            renvoi("Corrigé de " + match[0], 291 if int(match[1]) <= 9 else 292)
        if n in (291, 292):
            for source, libelle in titres.items():
                if m := re.match(r"Q(\d+)\b", libelle):
                    if (n == 291) == (int(m[1]) <= 9):
                        renvoi(m[0], source)
        if n in figures:
            renvoi("Planche illustrée", figures[n]["planche"])
        for src, fig in figures.items():
            if fig["planche"] == n:
                renvoi(f"Expérience p. {src}", src)
        if n in questions:
            renvoi(
                "Atlas des erreurs",
                next(
                    int(url[3:])
                    for url, _, _, y, *_ in zones
                    if url.startswith("#p=") and y > 96.5
                ),
            )
        for url, legende, _, y, *_ in zones:
            if n in (253, 254, 255, 256) and 84 < y < 88 and url.startswith("https://"):
                aides[legende] = url
            elif url.startswith("https://fidle.cnrs.fr/"):
                aides["Programme FIDLE" if n == 299 else legende] = url
            elif n == 227 and "AWdyVhnQKa4" in url:
                aides["FIDLE · Calcul distribué"] = url
            elif url.startswith("https://d2l.ai/"):
                noms = {
                    "conv-layer.html": "Convolutions",
                    "padding-and-strides.html": "Pas et remplissage",
                    "value-iter.html": "Équations de Bellman",
                    "mdl-coding-compression.html": "Perplexité",
                    "mdl-test-functions-transport.html": "Transport",
                    "mdl-svd-low-rank.html": "Rang",
                    "mdl-numerical-solvers.html": "Pas du gradient",
                    "mdl-latent-em-elbo.html": "Modèles de mélange",
                    "environment-and-distribution-shift.html": "Changement de distribution",
                }
                sujet = noms.get(url.rsplit("/", 1)[1])
                aides["D2L · " + sujet if sujet else "Dive into Deep Learning"] = url
            if url.startswith(RESSOURCES):
                suffixe = Path(url).suffix
                if suffixe in (".ipynb", ".py", ".html", ".gif"):
                    nom = {
                        ".ipynb": "Notebook Python",
                        ".py": "Script Python",
                        ".html": "Cartes de révision"
                        if atlas.FICHIER in url
                        else "Atelier interactif",
                        ".gif": "Animation",
                    }.get(suffixe)
                    if url not in aides.values():
                        if nom in aides:
                            nom += " " + str(1 + sum(k.startswith(nom) for k in aides))
                        aides[nom] = url
        texte = "\n".join(
            propre(b[4])
            for b in p.get_text("blocks")
            if b[1] < 796 and b[6] == 0 and propre(b[4])
        )
        if n >= 233 and n <= 280:
            titre = (
                f"Défi {(n - 233) // 2 + 3} · "
                + ("Corrigé · " if n % 2 == 0 else "")
                + titre
            )
        elif n in (231, 232):
            titre = "Défis 1 et 2 · " + titre
        pages.append(
            dict(
                n=n,
                t=titre,
                part=partie,
                txt=texte,
                liens=zones,
                aides=aides,
                carte=questions.get(n),
                image=vignette(n),
                **ecran.get(n, {}),
            )
        )
    return dict(
        pages=pages,
        parties=parties,
        figures=figures,
        pdf=RESSOURCES + GUIDE,
        edition=livre["edition"],
        sha256=livre["sha256"],
    )


def markdown(data):
    """Les pages sont aussi lisibles sur GitHub, où le HTML ne s’exécute pas."""
    pages = data["pages"]

    def lien(n, libelle):
        return f"[{libelle}]({destination(n)})"

    def nav(n):
        a = []
        if n > 1:
            a.append(lien(n - 1, "← Page précédente"))
        a.append("[Sommaire](README.md)")
        if n < len(pages):
            a.append(lien(n + 1, "Page suivante →"))
        return "  ·  ".join(a)

    resume = [
        "# Lire les mathématiques de l’IA",
        "",
        f"Édition {data['edition']} · {len(pages)} pages · [Guide en PDF]({BASE}{GUIDE})",
        "",
        "Ces cahiers reprennent la pagination du PDF. Sélectionnez une leçon puis cliquez sur la page pour agrandir ses formules.",
        "",
        " | ".join(
            lien(n, t)
            for n, t in [
                (3, "Reprendre les bases"),
                (30, "Analyser des données"),
                (65, "Lire un article d’IA"),
                (153, "Tester sa lecture"),
            ]
        ),
        "",
        " | ".join(
            lien(n, t)
            for n, t in [
                (215, "RAG"),
                (221, "Symboles"),
                (223, "Index"),
                (226, "Références"),
                (231, "Défis"),
                (281, "Atlas des erreurs"),
                (289, "Expériences en images"),
                (291, "Corrigés"),
            ]
        ),
        "",
        "Le [lecteur web des six volumes](index.html) propose les 300 pages du guide en lecture adaptable ou en fac-similé, avec recherche, signets et figures interactives. Sur GitHub, téléchargez le dépôt puis ouvrez le fichier `livres/lecture_mathematiques_ia_fr/index.html` dans le dossier décompressé.",
        "",
    ]
    cahiers = {}
    for p in pages:
        n = p["n"]
        titre = html.escape(p["t"]).replace("[", "&#91;").replace("]", "&#93;")
        if n in data["parties"]:
            resume += ["## " + data["parties"][n], ""]
        resume.append("- " + lien(n, f"{n} · {titre}"))
        lignes = cahiers.setdefault(
            cahier(n), [f"# Lire les mathématiques de l’IA · pages {n} à {n + 9}", ""]
        )
        lignes += [f"## Page {n}", "", f"**{titre}**", "", nav(n), ""]
        if p["aides"]:
            lignes += [
                " · ".join(
                    lien(int(url[3:]), lib)
                    if url.startswith("#p=")
                    else f"[{lib}]({url})"
                    for lib, url in p["aides"].items()
                ),
                "",
            ]
        lignes += [f"[![Page {n} · {titre}]({p['image']})]({p['image']})", ""]
        if fig := data["figures"].get(n):
            lignes += [
                f"**{fig['titre']}**",
                "",
                f"![{fig['desc']}]({RESSOURCES}{fig['nom']})",
                "",
                fig["note"],
                "",
                f"[Approfondir avec Dive into Deep Learning]({fig['url']})",
                "",
            ]
        if p["carte"]:
            question, reponse = p["carte"]
            lignes += [
                "<details>",
                f"<summary>{html.escape(question)}</summary>",
                "",
                html.escape(reponse),
                "",
                "</details>",
                "",
            ]
        lignes += [nav(n), "", "---", ""]
    cahiers["README.md"] = resume
    return {
        f: ("\n".join(lignes).strip() + "\n").encode() for f, lignes in cahiers.items()
    }


def etat():
    if not SORTIE.exists():
        return {}
    if SORTIE.is_symlink() or (SORTIE / "pages").is_symlink():
        raise ValueError("Le dossier de lecture doit être un dossier local.")
    return {
        str(p.relative_to(SORTIE)): sha(p.read_bytes())
        for p in SORTIE.rglob("*")
        if p.is_file()
    }


def construire(ecrire=False, recalcul=False):
    ancien = etat()
    info = {}
    if ancien:
        info = json.loads((SORTIE / INVENTAIRE).read_text(encoding="utf-8"))
        if info["fichiers"] != {f: h for f, h in ancien.items() if f != INVENTAIRE}:
            raise ValueError("Des pages ont été modifiées en dehors du générateur.")
    livres = json.loads(PUBLICATION.read_text(encoding="utf-8"))["books"]
    livre = next(x for x in livres if x["pdf"] == GUIDE)
    contenu_pdf = (LIVRES / GUIDE).read_bytes()
    if sha(contenu_pdf) != livre["sha256"]:
        raise ValueError("Le PDF et le catalogue ne correspondent pas.")
    cache = (
        not recalcul
        and info.get("pdf") == livre["sha256"]
        and info.get("rendu") == RENDU
    )
    with pdf.open(stream=contenu_pdf, filetype="pdf") as doc:
        data = contenu(doc, livre)
        sorties = markdown(data)
        modele = MODELE.read_text(encoding="utf-8")
        for cle, suffixe in (("__CSS__", "css"), ("__CODE__", "js")):
            composant = DOSSIER / f"lecteur_collection_reseaux_fr.{suffixe}"
            assert modele.count(cle) == 1
            modele = modele.replace(cle, composant.read_text(encoding="utf-8"))
        # Les anciens favoris #p=N, y compris les quatre expériences, restent valables.
        url = os.path.relpath(collection.SORTIE / "index.html", SORTIE)
        sorties["index.html"] = f"""<!doctype html>
<html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lire les mathématiques de l’IA</title>
<a href="{url}#v=maths&amp;p=2">Lire les mathématiques de l’IA dans la collection</a>
<script>
const page=new URLSearchParams(location.hash.slice(1));
page.set("v","maths");
if(!page.has("p")){{
 let n=2;
 try{{n=Number(localStorage.getItem("maths-ia-{data["edition"]}-page"))||2}}catch{{}}
 page.set("p",n)
}}
location.replace("{url}#"+page);
</script></html>
""".encode()
        for n, p in enumerate(doc, 1):
            nom = vignette(n)
            sorties[nom] = (
                (SORTIE / nom).read_bytes() if cache and nom in ancien else raster(p)
            )
    empreintes = {f: sha(b) for f, b in sorted(sorties.items())}
    sorties[INVENTAIRE] = (
        json.dumps(
            dict(pdf=livre["sha256"], rendu=RENDU, fichiers=empreintes),
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    ).encode()
    differences = [f for f, b in sorties.items() if sha(b) != ancien.get(f)]
    if set(ancien) - set(sorties):
        raise ValueError("Contrôler les fichiers qui ne figurent plus dans le guide.")
    collection.construire(livres, data, modele, ecrire, recalcul)
    if differences:
        if not ecrire:
            raise ValueError(
                f"{len(differences)} fichiers à actualiser dans le lecteur"
            )
        with tempfile.TemporaryDirectory(dir=LIVRES, prefix=".lecture-maths-") as rep:
            zone = Path(rep) / SORTIE.name
            for f in differences:
                cible = zone / f
                cible.parent.mkdir(parents=True, exist_ok=True)
                cible.write_bytes(sorties[f])
            if (
                etat() != ancien
                or sha((LIVRES / GUIDE).read_bytes()) != livre["sha256"]
            ):
                raise RuntimeError(
                    "Le guide ou sa lecture en ligne a changé pendant le rendu."
                )
            if not SORTIE.exists():
                os.rename(zone, SORTIE)
            else:
                (SORTIE / "pages").mkdir(exist_ok=True)
                for f in differences:
                    os.replace(zone / f, SORTIE / f)
    assert etat() == {f: sha(b) for f, b in sorties.items()}
    print(
        f"{len(data['pages'])} pages, {sum(len(p['liens']) for p in data['pages'])} liens, {len(data['figures'])} expériences. {len(differences)} fichiers actualisés."
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--write", action="store_true", help="Actualiser le lecteur et ses cahiers"
    )
    cli.add_argument(
        "--recalcul",
        action="store_true",
        help="Recalculer aussi les images déjà vérifiées",
    )
    args = cli.parse_args()
    construire(args.write, args.recalcul)
