"""Régressions des liens publics, y compris les aperçus GitHub et les couvertures inversées."""

import json
from pathlib import Path
import unittest

if __package__:
    from . import verifier_liens_pdf_collection as gate
else:
    import verifier_liens_pdf_collection as gate

ROOT = Path(__file__).resolve().parents[1]
BOOKS = {b["pdf"]: b for b in json.loads((ROOT / gate.MANIFEST).read_bytes())["books"]}
GUIDE = next(n for n, v in BOOKS.items() if "learning_assessment" in v)


class Publication(unittest.TestCase):
    def test_collection(self):
        gate.verify(ROOT)

    def test_reject_previews(self):
        for url in (
            GUIDE,
            "livres/" + GUIDE + "?raw=true",
            "https://github.com/jpmorard/les-grandes-idees-des-reseaux/blob/main/livres/"
            + GUIDE,
            gate.BASE + GUIDE + "#page=9999",
        ):
            for text in (
                f"[Lire]({url})",
                f'<a href="{url}">Lire</a>',
                f"[lire]: {url}",
            ):
                with self.subTest(text=text), self.assertRaises(ValueError):
                    gate.check_links("exemple.md", text, BOOKS)

    def test_external_paper(self):
        gate.check_links(
            "article.md", "[Étude](https://example.org/article.pdf)", BOOKS
        )

    def test_wrong_cover_and_missing_download(self):
        path = "livres/README.md"
        text = (ROOT / path).read_text()
        for bad in (
            text.replace(
                gate.BASE + GUIDE, gate.BASE + next(n for n in BOOKS if n != GUIDE), 1
            ),
            text.replace("[Télécharger le PDF]", "[Absent]", 1),
        ):
            with self.assertRaises(ValueError):
                gate.check_index(path, bad, BOOKS)

    def test_missing_exercise_link(self):
        with self.assertRaises(ValueError):
            gate.check_bank(
                {"cases": [{"case_id": "test", "student_prompt": "Sans lien"}]}, BOOKS
            )


if __name__ == "__main__":
    unittest.main()
