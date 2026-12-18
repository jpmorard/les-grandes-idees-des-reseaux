"""Vérifier le lecteur ainsi que les pages et les ancres des cahiers GitHub."""

import argparse
import hashlib
from pathlib import Path
import json
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

import pymupdf as pdf
from PIL import Image

if __package__:
    from . import assembler_lecture_en_ligne_mathematiques_ia_fr as lecture
    from . import verifier_liens_pdf_collection as verif
else:
    import assembler_lecture_en_ligne_mathematiques_ia_fr as lecture
    import verifier_liens_pdf_collection as verif


def verifier_libelles_svg(pg):
    """Contrôler les boîtes de texte après chargement des polices et transformations."""
    root = lecture.LIVRES.parent
    dessins = [
        *sorted(lecture.LIVRES.glob("*.svg")),
        *sorted((root / "assets").glob("*.svg")),
        root / "cover.svg",
        *sorted((lecture.collection.SORTIE / "schemas").glob("*.svg")),
    ]
    for fichier in dessins:
        pg.goto(fichier.as_uri())
        erreurs = pg.evaluate("""async () => {
          await document.fonts.ready;
          const svg=document.querySelector("svg"), cadre=svg.viewBox.baseVal;
          const inverse=svg.getScreenCTM().inverse();
          const mots=[...svg.querySelectorAll("text")].filter(t=>t.textContent.trim()).map(t=>{
            const {x,y,width,height}=t.getBBox(),m=inverse.multiply(t.getScreenCTM());
            const a=new DOMPoint(x,y).matrixTransform(m);
            const b=new DOMPoint(x+width,y+height).matrixTransform(m);
            return [a.x,a.y,b.x,b.y,t.textContent.trim()]
          });
          const erreurs=[];
          for(const [k,[x,y,u,v,s]] of mots.entries()){
            if(x<-.1||y<-.1||u>cadre.width+.1||v>cadre.height+.1)erreurs.push([s,"hors cadre"]);
            for(const [a,b,c,d,z] of mots.slice(k+1)){
              const largeur=Math.min(c,u)-Math.max(x,a), hauteur=Math.min(d,v)-Math.max(y,b);
              // Les boîtes de fonte comprennent les réserves d'accents et les jambages.
              if(largeur>1&&hauteur>Math.min(v-y,d-b)*.21)erreurs.push([s,z])
            }
          }
          return erreurs
        }""")
        assert not erreurs, (fichier.name, erreurs)
    print(len(dessins), "SVG contrôlés dans Chromium")


def verifier_libelles_pdf(doc, pages):
    """Les mots du dessin doivent rester dans leur cadre, sans superposition."""
    for page, fiche in zip(doc, pages, strict=True):
        nombre = sum(b[0] == "svg" for b in fiche.get("flux", []))
        if not nombre:
            continue
        cadres = [
            pdf.Rect(box) * page.transformation_matrix
            for _, _, parent, box in page.get_xobjects()
            if not parent and pdf.Rect(box).width > 350 and pdf.Rect(box).height > 45
        ]
        assert len(cadres) == nombre, fiche["n"]
        for cadre in cadres:
            mots = [
                (pdf.Rect(w[:4]), w[4])
                for w in page.get_text("words")
                if cadre.contains(pdf.Rect(w[:4]).tl)
            ]
            assert mots, fiche["n"]
            for i, (zone, texte) in enumerate(mots):
                assert "\ufffd" not in texte and "\x00" not in texte
                assert zone.x1 <= cadre.x1 + 1 and zone.y1 <= cadre.y1 + 1, (
                    fiche["n"],
                    texte,
                )
                for autre, libelle in mots[i + 1 :]:
                    collision = zone & autre
                    assert collision.width <= 2 or collision.height <= 0.48 * min(
                        zone.height, autre.height
                    ), (fiche["n"], texte, libelle)


def verifier_collection(catalogue, livres):
    """Contrôler le navigateur hors ligne avec les destinations exactes des PDF."""
    racine = lecture.collection.SORTIE
    ids = {v["pdf"].split("/")[-1]: i for i, v in catalogue.items()}
    assert set(ids) == set(livres)
    pages = liens = ponts = 0
    for fichier, id_livre in ids.items():
        livre = catalogue[id_livre]
        assert livre["sha256"] == livres[fichier]["sha256"]
        assert (racine / livre["couverture"]).is_file()
        with pdf.open(lecture.LIVRES / fichier) as doc:
            assert len(doc) == len(livre["pages"]) == livres[fichier]["pages"]
            verifier_libelles_pdf(doc, livre["pages"])
            for p, fiche in zip(doc, livre["pages"], strict=True):
                pages += 1
                assert p.number + 1 == fiche["n"] and fiche["t"] and fiche["txt"]
                assert fiche["part"] in (int(k) for k in livre["parties"])
                for bloc in fiche.get("flux", []):
                    if bloc[0] == "svg":
                        assert (racine / bloc[1]).is_file()
                    elif bloc[0] == "visuel":
                        x, y, droite, bas = bloc[1:5]
                        assert (
                            0 <= x < droite <= p.rect.width + 1
                            and 0 <= y < bas <= p.rect.height + 1
                        )
                    elif bloc[0] == "tableau":
                        assert all(len(ligne) == len(bloc[1][0]) for ligne in bloc[1])
                if id_livre != "maths":
                    assert p.number == 0 or fiche["flux"]
                    with Image.open(racine / fiche["image"]) as image:
                        assert image.width >= 1785 and image.height >= 2525
                        image.load()
                for pdf_lien, zone in zip(p.get_links(), fiche["liens"], strict=True):
                    liens += 1
                    if pdf_lien["kind"] in (pdf.LINK_GOTO, pdf.LINK_GOTOR):
                        id_cible = ids.get(pdf_lien.get("file", fichier))
                        cible = pdf_lien["page"] + 1
                        assert id_cible and 0 < cible <= len(
                            catalogue[id_cible]["pages"]
                        )
                        if id_cible != id_livre:
                            ponts += 1
                        if id_livre == "maths":
                            assert zone[0] in (
                                f"#p={cible}",
                                f"{livre['pdf'].rsplit('/', 1)[0]}/{pdf_lien.get('file')}#page={cible}",
                            )
                        else:
                            assert zone[0] == f"#v={id_cible}&p={cible}"
                    elif id_livre != "maths":
                        assert zone[0] == pdf_lien["uri"]
    print(f"{pages} pages, {liens} liens dont {ponts} renvois entre volumes")


def parcourir_pages(browser):
    """La fenêtre doit rester fixe, y compris devant une équation ou une table large."""
    pg = browser.new_page(viewport={"width": 320, "height": 780})
    try:
        erreurs = []
        pg.on("pageerror", lambda e: erreurs.append(str(e)))
        pg.context.set_offline(True)
        pg.goto((lecture.LIVRES.parent / "index.html").as_uri())
        pg.wait_for_selector("#rayon .couverture")
        stats = pg.evaluate("""()=>{
          const bilan={pages:0,liens:0,ponts:0,formules:0,tableaux:0};
          for(const livre of livres){
            for(const p of livre.pages){
              const cible=adresse(livre.id,p.n);
              history.replaceState(null,"",cible);
              afficher();
              const corps=document.getElementById("contenu");
              if(!corps.childElementCount||corps.scrollWidth>corps.clientWidth+2||
                 document.documentElement.scrollWidth>innerWidth)throw Error(cible);
              const attendus=Number(!!p.schema)+Object.keys(p.lectures||{}).length+(p.flux||[]).filter(b=>b[0]==="svg").length;
              const explications=corps.querySelectorAll("figure .raisonnement");
              if(explications.length!==attendus)throw Error(cible+" · explications");
              for(const detail of explications)detail.open=true;
              if(corps.scrollWidth>corps.clientWidth+2)throw Error(cible+" · largeur");
              bilan.pages++;
              bilan.formules+=corps.querySelectorAll("math").length;
              bilan.tableaux+=corps.querySelectorAll("table").length;
              const zones=document.getElementById("zones");
              if(zones.childElementCount!==p.liens.length)throw Error(cible);
              bilan.liens+=zones.childElementCount;
              for(const lien of document.querySelectorAll("#zones a[href^='#v='], #contenu a[href^='#v='], #ressources a[href^='#v=']")){
                const param=new URLSearchParams(lien.hash.slice(1));
                const id=param.get("v"),n=Number(param.get("p"));
                if(!catalogue[id]?.pages[n-1])throw Error(lien.hash);
                if(zones.contains(lien)&&id!==livre.id)bilan.ponts++;
              }
            }
          }
          return bilan
        }""")
        assert not erreurs, erreurs
        assert (
            stats["pages"] == 1131 and stats["liens"] == 6191 and stats["ponts"] == 140
        )
        assert stats["formules"] >= 159 and stats["tableaux"] >= 280
        print("Lecture à 320 pixels", stats)
    finally:
        pg.close()


def verifier_illustrations(catalogue):
    """Toutes les étapes affichées et tous les schémas sont issus des originaux."""
    racine = lecture.collection.SORTIE
    dessins = [
        b
        for v in catalogue.values()
        for p in v["pages"]
        for b in p.get("flux", [])
        if b[0] == "svg"
    ]
    assert len(dessins) == len({b[1] for b in dessins}) == 93
    for b in dessins:
        svg = ElementTree.parse(racine / b[1])
        assert b[2] == svg.findtext("{http://www.w3.org/2000/svg}desc").strip()
        assert b[3] == svg.findtext("{http://www.w3.org/2000/svg}title").strip()
    films = catalogue["maths"]["animations"]
    assert len(films) == 4
    compte = 0
    for film in films:
        with Image.open(racine / film["gif"]) as gif:
            assert len(film["images"]) == gif.n_frames
            for i, (path, duree) in enumerate(film["images"]):
                gif.seek(i)
                assert duree == gif.info["duration"]
                with Image.open(racine / path) as img:
                    assert img.size == gif.size
                    assert img.convert("RGB").tobytes() == gif.convert("RGB").tobytes()
                compte += 1
    print(len(dessins), "dessins et", compte, "étapes vérifiés")


def verifier_lectures(catalogue):
    """Les explications suivent leur figure dans le lecteur et dans les PDF."""
    guides = catalogue["maths"]["lectures"]
    initiaux = json.loads((lecture.LIVRES / "raisonner_avec_les_illustrations_fr.json").read_text(encoding="utf-8"))
    nouveaux = {}
    volumes = set()
    grands = set()
    for ident, livre in catalogue.items():
        for page in livre["pages"]:
            if "schema" not in page:
                continue
            dessin = page["schema"]
            chemin = Path(dessin["chemin"])
            assert chemin.parent == Path("schemas") and chemin.name not in nouveaux
            svg = ElementTree.parse(lecture.collection.SORTIE / chemin)
            guide = guides[chemin.name]
            assert svg.findtext("{*}title") == guide["question"]
            assert svg.findtext("{*}desc") == dessin["description"] == guide["raisonnement"]
            assert 0 <= dessin["apres"] < len(page["flux"])
            if dessin.get("detaille"):
                assert svg.getroot().get("viewBox") == "0 0 640 460"
                grands.add((ident, page["n"]))
            nouveaux[chemin.name] = guide
            volumes.add(ident)
    assert volumes == set(catalogue) and len(nouveaux) == 25
    assert grands == {
        ("parcours", 31), ("idees", 16), ("reseaux", 63), ("reseaux", 101),
        ("ia", 23), ("ensi", 13), ("maths", 177), ("maths", 194), ("maths", 200),
    }
    assert not initiaux.keys() & nouveaux.keys()
    assert guides == {**initiaux, **nouveaux} and len(guides) == 127
    assert all(f["question"].endswith(" ?") and f["raisonnement"] and f["prolongement"] for f in guides.values())
    extraits = json.loads((lecture.LIVRES / "lectures_des_schemas_integres_fr.json").read_text(encoding="utf-8"))
    total_notes = total_extraits = 0
    for ident, livre in catalogue.items():
        assert extraits[ident]
        fichier = lecture.LIVRES / Path(livre["pdf"]).name
        with pdf.open(fichier) as doc:
            for page, fiche in zip(doc, livre["pages"], strict=True):
                for i, guide in fiche.get("lectures", {}).items():
                    source = extraits[ident][str(fiche["n"]) + "." + i]
                    assert fiche["flux"][int(i)][0] == "visuel"
                    assert all(guide[cle] == source[cle] for cle in ("question", "raisonnement"))
                    total_extraits += 1
                noms = [Path(b[1]).name for b in fiche.get("flux", []) if b[0] == "svg"]
                notes = sorted(
                    (a.rect.y0, a.info["content"]) for a in page.annots()
                    if a.info["title"] == "Lire la figure"
                )
                for nom, (_, texte) in zip(noms, notes, strict=True):
                    assert texte == "\n\n".join(guides[nom][cle] for cle in ("question", "raisonnement", "prolongement"))
                    total_notes += 1
    assert total_notes == 93 and total_extraits == sum(map(len, extraits.values())) == 164
    print(total_notes, "notes PDF et", total_extraits, "lectures intégrées vérifiées")


def examiner_cahier(pg):
    url = (lecture.collection.SORTIE / "index.html").as_uri()
    pg.set_viewport_size(dict(width=320, height=800))
    pg.goto(url)
    pg.click("#rayon + .lienCahier")
    pg.wait_for_selector("article")
    assert pg.locator("article").count() == 127
    assert pg.locator("#theme1 article.bref").count() == 16
    assert pg.locator("#raisonnements article").count() == 9
    assert pg.locator(".essai").count() == 4
    for nom, valeur, extrait in [
        ("palmares_et_inversion_des_taux", "50", "47,5 %"),
        ("file_attente_deux_lectures_du_cumul", "3", "30 Mbit"),
        ("markov_point_fixe_et_trajectoires", "0.5", "seul départ"),
        ("svm_couronne_des_desaccords", "2.24", "s’accordent"),
    ]:
        essai = pg.locator("#" + nom + "_fr .essai")
        curseur = essai.locator("input")
        avant = curseur.input_value()
        curseur.fill(valeur)
        assert extrait in essai.locator("output").inner_text()
        assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        essai.locator("button").press("Enter")
        assert curseur.input_value() == avant
    assert pg.locator("article details[open]").count() == 0
    assert pg.evaluate("Array.from(document.images).every(i=>i.naturalWidth && i.alt)")
    pg.click("#reponses")
    assert pg.locator("article details[open]").count() == 127
    assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
    pg.click("#reponses")
    assert pg.locator("article details[open]").count() == 0
    pg.click('#regression_droite_heures_creuses_fr a[href*="p=171"]')
    pg.wait_for_selector("#contenu .planche .questionFigure")
    assert "40" in pg.locator("#contenu .planche img").first.get_attribute("alt")
    for ident, n in [("maths", 171), ("idees", 9), ("reseaux", 478), ("ia", 73), ("ensi", 15), ("parcours", 34)]:
        pg.goto(f"{url}#v={ident}&p={n}")
        pg.wait_for_function("n=>document.getElementById('numero').value===String(n)", arg=n)
        bloc = pg.locator("#contenu figure .raisonnement").first
        assert not bloc.locator("p").first.is_visible()
        bloc.locator("summary").press("Enter")
        assert bloc.locator("p").first.is_visible()
        assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        bloc.locator("summary").press("Space")
        assert not bloc.locator("p").first.is_visible()
    pg.goto(url + "#v=maths&p=177")
    ouvrir = pg.locator(".schemaDetaille .ouvrirImage")
    ouvrir.press("Enter")
    pg.wait_for_function("document.querySelector('#loupeImage img')?.naturalWidth===640")
    pg.keyboard.press("Escape")
    assert ouvrir.evaluate("e=>document.activeElement===e")
    pg.goto(url + "#v=maths&p=232")
    pg.wait_for_selector(".schemaBref .ouvrirImage")
    pg.click(".schemaBref .ouvrirImage")
    pg.wait_for_function("document.querySelector('#loupeImage img')?.naturalWidth===440")
    pg.keyboard.press("Escape")
    assert pg.locator(".schemaBref .ouvrirImage").evaluate("e=>document.activeElement===e")
    print("Cahier et questions des six volumes accessibles au clavier, hors ligne")


def manipuler_illustrations(pg):
    url = (lecture.collection.SORTIE / "index.html").as_uri()
    pg.set_viewport_size(dict(width=360, height=800))
    for ident, n in [("maths", 5), ("reseaux", 475), ("ia", 224), ("maths", 289)]:
        pg.goto(f"{url}#v={ident}&p={n}")
        pg.wait_for_function(
            "n=>document.getElementById('numero').value===String(n)", arg=n
        )
        bouton = pg.locator("#contenu .planche .ouvrirImage").first
        bouton.click()
        pg.wait_for_function(
            "document.querySelector('#loupeImage img')?.naturalWidth>0"
        )
        assert pg.locator("#loupeImage .visuel").bounding_box()["height"] > 25
        pg.keyboard.press("+")
        assert pg.locator("#loupeImage output").inner_text() == "150 %"
        assert pg.locator("#loupeImage>div").evaluate("e=>e.scrollWidth>e.clientWidth")
        pg.click("#loupeImage button[title='Adapter au cadre']")
        pg.click("#loupeImage button[aria-label='Fermer']")
        assert not pg.locator("#loupeImage").is_visible()
        assert bouton.evaluate("e=>document.activeElement===e")
    for n in (40, 176, 239, 259):
        pg.goto(f"{url}#v=maths&p={n}")
        pg.wait_for_function(
            "n=>document.getElementById('numero').value===String(n)", arg=n
        )
        pg.wait_for_selector(".film")
        pg.click(".pupitre button")
        pg.wait_for_function("document.querySelector('.pupitre input').value!=='0'")
        pg.click(".pupitre button")
        assert pg.inner_text(".pupitre button") == "Lire"
        pg.press(".pupitre input", "End")
        pg.wait_for_function("document.querySelector('.film img').naturalWidth===960")
        assert pg.inner_text(".pupitre button") == "Rejouer"
        assert pg.locator(".pupitre button").last.is_disabled()
        pg.click(".arretImage")
        assert pg.locator("#loupeImage img").get_attribute("src") == pg.locator(
            ".film img"
        ).get_attribute("src")
        pg.keyboard.press("Escape")
        pg.press(".pupitre input", "Home")
        assert pg.locator(".pupitre input").input_value() == "0"
    print("Zoom, clavier, focus et arrêt sur image vérifiés")


def bibliotheque(pg):
    url = (lecture.collection.SORTIE / "index.html").as_uri()
    pg.goto(url)
    assert pg.locator("#rayon .couverture").count() == 6
    for w in [1440, 1024, 861, 768, 390, 320]:
        pg.set_viewport_size(dict(width=w, height=880))
        for mode in ["#table", "#mosaique"]:
            pg.click(mode)
            assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth"), (
                w,
                mode,
            )
    pg.set_viewport_size(dict(width=1280, height=880))
    pg.click("#theme")
    assert pg.locator("html").get_attribute("class") == "sombre"
    pg.click("#theme")
    pg.keyboard.press("/")
    pg.fill("#requete", "régression linéaire")
    pg.select_option("#limite", "maths")
    assert pg.locator('#resultats a[href="#v=maths&p=171"]').count()
    pg.fill("#requete", "zzzxxyz")
    assert "Aucun résultat" in pg.inner_text("#bilan")
    pg.keyboard.press("Escape")
    for ident in lecture.collection.IDENTIFIANTS:
        pg.click(f'#rayon a.couverture[href="#v={ident}&p=2"]')
        pg.wait_for_selector("#contenu .chapitre")
        assert pg.input_value("#volume") == ident
        pg.click("#bibliotheque")
    pg.goto(url + "#v=ia&p=6")
    pg.wait_for_selector("#contenu table")
    pg.click("#marquer")
    pg.click("#bibliotheque")
    pg.click("#mes")
    pg.click('#resultats a[href="#v=ia&p=6"]')
    pg.wait_for_selector("#contenu table")
    pg.click("#marquer")
    pg.goto(url + "#v=parcours&p=3")
    pg.click('#ressources a[href^="#v=idees"]')
    pg.wait_for_function('document.getElementById("volume").value==="idees"')
    pg.goto(url + "#v=maths&p=195")
    pg.wait_for_selector("#contenu math")
    pg.click("#contenu .ouvrirImage")
    pg.wait_for_selector("#loupeImage[open]")
    pg.keyboard.press("Escape")
    pg.click("#grossir")
    pg.click("#reduire")
    pg.goto(url + "#v=maths&p=221")
    assert pg.locator("#contenu math").count() == 16
    print(
        "Six livres, changements de volume, signets, recherche globale, thèmes, formules et agrandissement vérifiés"
    )


def verifier():
    lecture.construire()
    root = lecture.SORTIE
    livres = lecture.LIVRES
    books = {b["pdf"]: b for b in json.loads(lecture.PUBLICATION.read_text())["books"]}
    collection = lecture.collection.SORTIE
    html = (collection / "index.html").read_text()
    catalogue = json.loads(html.split('id="donnees">')[1].split("</script>")[0])
    verifier_collection(catalogue, books)
    verifier_illustrations(catalogue)
    verifier_lectures(catalogue)
    data = catalogue["maths"]
    manifest = books[lecture.GUIDE]
    assert (
        data["sha256"]
        == manifest["sha256"]
        == hashlib.sha256((livres / lecture.GUIDE).read_bytes()).hexdigest()
    )
    compte = 0
    for path in [
        *root.glob("*.md"),
        root / "index.html",
        collection / "index.html",
        lecture.MODELE,
    ]:
        texte = path.read_text()
        verif.check_links(str(path), texte, books)
        if path.suffix == ".html":
            continue
        for m in re.finditer(r"\]\(([^\)]+)\)", texte):
            link = urlsplit(m[1])
            if link.scheme:
                continue
            dest = (path.parent / unquote(link.path)).resolve()
            assert dest.is_relative_to(livres) and dest.is_file(), (path.name, m[1])
            if link.fragment:
                fragment = link.fragment
                assert fragment.startswith("page-"), fragment
                assert ("\n## Page " + fragment[5:] + "\n") in dest.read_text(), (
                    path.name,
                    m[1],
                )
            compte += 1
    print(compte, "liens locaux et ancres de cahiers contrôlés")
    with pdf.open(livres / lecture.GUIDE) as doc:
        assert len(doc) == len(data["pages"]) == 300
        assert len(set(q["n"] for q in data["pages"])) == len(doc)
        assert sum(bool(q["carte"]) for q in data["pages"]) == 238
        for p, fiche in zip(doc, data["pages"], strict=True):
            if fiche["n"] in (253, 254, 255, 256):
                cours = [
                    url
                    for label, url in fiche["aides"].items()
                    if label.startswith("FIDLE")
                ]
                assert len(cours) == 1 and cours[0].startswith(
                    "https://fidle.cnrs.fr/w3/archives/"
                )
                assert (
                    sum(url.startswith("https://") for url in fiche["aides"].values())
                    == 3
                )
            for url, *_ in fiche["liens"]:
                if url.startswith("https://d2l.ai/"):
                    assert url in fiche["aides"].values()
            if fiche["n"] in (255, 256):
                assert fiche["aides"]["Vidéo à 1 h 35 min 19 s"].endswith("t=5719s")
            if fiche["n"] == 299:
                assert (
                    fiche["aides"]["Programme FIDLE"]
                    == "https://fidle.cnrs.fr/w3/formation.html"
                )
            nom = fiche["image"]
            assert fiche["n"] == p.number + 1 and fiche["t"] and fiche["txt"]
            assert len(fiche["liens"]) == len(p.get_links())
            with Image.open(collection / nom) as img:
                assert img.width >= 1785 and img.height >= 2525, nom
                img.load()
            for url, *_ in fiche["liens"] + [[u] for u in fiche["aides"].values()]:
                if url.startswith("#p="):
                    assert 0 < int(url[3:]) <= len(doc)
                elif not url.startswith(("https://", "http://")):
                    dest = (root / unquote(urlsplit(url).path)).resolve()
                    assert dest.is_file() and dest.is_relative_to(livres), url
        for n, f in data["figures"].items():
            assert doc.embfile_get(f["nom"]) == (root / f["chemin"]).read_bytes()
        for n in [153, 219, *range(229, 280, 2)]:
            assert data["pages"][n - 1]["aides"]["Voir le corrigé"] == "#p=" + str(
                n + 1
            )
            assert data["pages"][n]["aides"]["Revoir l’énoncé"] == "#p=" + str(n)
    print("300 images décodées, 238 cartes, 28 paires et renvois contrôlés")


def navigateur():
    """Exercer des parcours de lecture dans Chromium, réseau désactivé."""
    from playwright.sync_api import sync_playwright

    ancien = (lecture.SORTIE / "index.html").as_uri()
    page_url = (lecture.collection.SORTIE / "index.html").as_uri()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        try:
            pg = browser.new_page()
            pg.set_default_timeout(9000)
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.context.set_offline(True)
            verifier_libelles_svg(pg)
            parcourir_pages(browser)
            bibliotheque(pg)
            examiner_cahier(pg)
            manipuler_illustrations(pg)
            pg.goto(ancien + "#p=2")
            pg.wait_for_selector("#contenu .chapitre")
            assert pg.locator("html").get_attribute("lang") == "fr"

            def lire(s):
                return pg.locator(s).inner_text()

            def attendre(n):
                pg.wait_for_function(
                    "n=>document.getElementById('position').textContent.endsWith('p. '+n) && document.getElementById('image').complete && document.getElementById('image').naturalWidth>1000",
                    arg=n,
                    timeout=9000,
                )

            def aller(n):
                pg.fill("#numero", str(n))
                pg.press("#numero", "Enter")
                attendre(n)

            attendre(2)
            pg.goto(ancien + "#p=289&essai=68")
            attendre(289)
            pg.wait_for_selector("#reglage-68:focus")
            aller(2)
            assert pg.locator("#liste a").count() == 300
            assert pg.locator("#zones a").count() > 50
            for w in [1280, 768, 360, 320]:
                pg.set_viewport_size(dict(width=w, height=880))

                def ouvrir():
                    if w <= 860:
                        pg.click("#sommaireMobile")

                def ok():
                    assert pg.evaluate(
                        "document.documentElement.scrollWidth <= window.innerWidth"
                    ), (w, lire("#titre"))

                ouvrir()
                pg.click("#reset")
                pg.fill("#recherche", "regression lineaire")
                assert pg.locator('#liste a[data-page="171"]').count() == 1
                pg.fill("#recherche", "zzzzxxyyintrouvable")
                assert "Aucun résultat" in lire("#liste")
                for q, cible in (
                    ("défi 1", 231),
                    ("defi 2", 231),
                    ("Q1", 3),
                    ("Q 10", 12),
                    ("Q21", 138),
                    ("défi 19", 265),
                ):
                    pg.fill("#recherche", q)
                    assert pg.locator("#liste a").first.get_attribute(
                        "data-page"
                    ) == str(cible), lire("#liste")[:180]
                    assert pg.locator("#liste a").count() == (
                        1 if q.startswith("Q") else 2
                    )
                pg.fill("#recherche", "defi 25")
                assert (
                    pg.locator("#liste a").first.get_attribute("data-page") == "277"
                ), lire("#liste")[:240]
                pg.locator("#liste a").first.click()
                attendre(277)
                ok()
                assert "Notebook" in lire("#aides")
                pg.locator("#aides a", has_text="Voir le corrigé").click()
                attendre(278)
                pg.go_back()
                attendre(277)
                pg.click("#marquer")
                pg.reload()
                attendre(277)
                assert pg.get_attribute("#marquer", "aria-pressed") == "true"
                ouvrir()
                pg.click("#signets")
                assert pg.locator("#liste a").count() == 1
                pg.click("#reset")
                pg.select_option("#parties", "215")
                assert pg.locator("#liste a").count() == 76
                pg.click("#reset")
                pg.fill("#recherche", "page 277")
                pg.press("#recherche", "Enter")
                pg.click("#marquer")
                aller(68)
                pg.click("#carte summary")
                assert len(lire("#carte div")) > 25
                pg.click("#papier")
                pg.select_option("#zoom", label="200 %")
                assert pg.evaluate(
                    "document.querySelector('#cadre').scrollWidth>1.8*document.querySelector('#cadre').clientWidth"
                )
                ok()
                pg.select_option("#zoom", label="100 %")
                pg.click("#web")
                pg.click("#suiv")
                attendre(69)
                pg.keyboard.press("ArrowLeft")
                attendre(68)
                pg.locator("#aides a").first.click()
                pg.wait_for_selector("#reglage-68:focus")
                ok()
                aller(289)
                assert pg.locator(".experience").count() == 2
                for src, n, v, t in [
                    (39, 289, 2, "100"),
                    (68, 289, 1.1, "41,47"),
                    (239, 290, 6, "88,08"),
                    (174, 290, 40, "7,2"),
                ]:
                    if pg.input_value("#numero") != str(n):
                        aller(n)
                    pg.locator(f"#reglage-{src}").evaluate(
                        "(e,v)=>{e.value=v;e.dispatchEvent(new Event('input'))}", v
                    )
                    assert t in lire(f"#essai-{src} output"), lire(
                        f"#essai-{src} output"
                    )
                print(
                    "Recherche, signets, zoom, historique, renvois et quatre figures", w
                )
            pg.fill("#numero", "500")
            pg.press("#numero", "Enter")
            assert "Saisissez" in lire("#alerte")
            aller(300)
            assert pg.locator("#suiv").is_disabled()
            aller(1)
            assert pg.locator("#prec").is_disabled()
            pg.goto(page_url + "#p=301")
            attendre(2)
            assert "n’existe" in lire("#alerte")
            pg.goto(page_url + "#p=171")
            attendre(171)
            pg.click("#papier")
            pg.locator('#zones a[href="#v=maths&p=42"]').first.click()
            attendre(42)
            pg.reload()
            attendre(42)
            pg.goto(ancien)
            attendre(42)
            pg.evaluate("document.getElementById('image').src='page-absente.webp'")
            pg.wait_for_selector("#absent")
            assert "ne s’affiche pas" in lire("#absent")
            pg.add_init_script(
                "Object.defineProperty(window, 'localStorage', {get:()=>{throw new Error('Désactivé')}})"
            )
            pg.reload()
            attendre(42)
            assert "indisponible" in lire("#alerte")
            assert not errors, errors
            print("Navigation, reprise, stockage bloqué et image absente vérifiés")
        finally:
            browser.close()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--navigateur",
        action="store_true",
        help="Contrôler également le lecteur avec Playwright et Chromium",
    )
    args = cli.parse_args()
    verifier()
    if args.navigateur:
        navigateur()
