"""Vérifier le lecteur ainsi que les pages et les ancres des cahiers GitHub."""

import argparse
import hashlib
import json
import re
from urllib.parse import unquote, urlsplit

import pymupdf as pdf
from PIL import Image

if __package__:
    from . import assembler_lecture_en_ligne_mathematiques_ia_fr as lecture
    from . import verifier_liens_pdf_collection as verif
else:
    import assembler_lecture_en_ligne_mathematiques_ia_fr as lecture
    import verifier_liens_pdf_collection as verif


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
                        assert image.width >= 1190 and image.height >= 1683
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
                assert img.width >= 1190 and img.height >= 1683, nom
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
            parcourir_pages(browser)
            bibliotheque(pg)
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
