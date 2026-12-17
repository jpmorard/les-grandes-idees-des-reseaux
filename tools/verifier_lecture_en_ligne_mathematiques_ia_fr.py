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


def verifier():
    lecture.construire()
    root = lecture.SORTIE
    livres = lecture.LIVRES
    books = {b["pdf"]: b for b in json.loads(lecture.PUBLICATION.read_text())["books"]}
    html = (root / "index.html").read_text()
    data = json.loads(html.split('id="donnees">')[1].split("</script>")[0])
    manifest = books[lecture.GUIDE]
    assert (
        data["sha256"]
        == manifest["sha256"]
        == hashlib.sha256((livres / lecture.GUIDE).read_bytes()).hexdigest()
    )
    compte = 0
    for path in [*root.glob("*.md"), root / "index.html", lecture.MODELE]:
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
            with Image.open(root / nom) as img:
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

    page_url = (lecture.SORTIE / "index.html").as_uri()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        try:
            pg = browser.new_page()
            pg.set_default_timeout(9000)
            errors = []
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.context.set_offline(True)
            pg.goto(page_url)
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
            pg.goto(page_url + "#p=289&essai=68")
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
                pg.select_option("#zoom", label="200 %")
                assert pg.evaluate(
                    "document.querySelector('#cadre').scrollWidth>1.8*document.querySelector('#cadre').clientWidth"
                )
                ok()
                pg.select_option("#zoom", label="100 %")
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
            pg.locator('#zones a[href="#p=42"]').first.click()
            attendre(42)
            pg.reload()
            attendre(42)
            pg.goto(page_url)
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
