#!/usr/bin/env python3
"""Vérifier les téléchargements de la collection, hors ligne et sans dépendances."""

import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

BASE = "https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/"
MANIFEST = "livres/les_grandes_idees_des_reseaux_publication_fr.json"
BANK = "livres/parcours_agilab_mathematiques_ia_fr.json"
LINK = re.compile(
    r"""(?:\]\(\s*<?|href\s*=\s*['"]?|^\s*\[[^\]]+\]:\s*<?|<(?=https?://))([^\s<>'")]+)""",
    re.I | re.M,
)


def git(*args):
    return subprocess.check_output(["git", *args])


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


class Covers(HTMLParser):
    def __init__(self):
        super().__init__()
        self.href = None
        self.images = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "a":
            self.href = attr.get("href")
        if tag == "img":
            src = attr.get("src", "")
            if "couvertures/" in src:
                self.images.append((src, self.href))

    def handle_endtag(self, tag):
        if tag == "a":
            self.href = None


def check_links(path, text, books):
    for url in LINK.findall(text):
        parts = urlsplit(url)
        filename = unquote(parts.path).split("/")[-1]
        if not filename.lower().endswith(".pdf"):
            continue
        if (
            parts.netloc
            and filename not in books
            and "/les-grandes-idees-des-reseaux/" not in url
        ):
            continue
        require(
            filename in books and url.split("#")[0] == BASE + filename,
            f"{path} — lien PDF incorrect {url}. Utiliser {BASE}{filename}",
        )
        if parts.fragment:
            page = re.fullmatch(r"page=([1-9]\d*)", parts.fragment)
            require(
                page and int(page[1]) <= books[filename]["pages"],
                f"{path} — page invalide {url}",
            )


def check_index(path, text, books):
    parser = Covers()
    parser.feed(text)
    prefix = "livres/" if path == "README.md" else ""
    expected = [
        (prefix + b["preview"]["path"], BASE + name) for name, b in books.items()
    ]
    for pair in expected:
        require(
            parser.images.count(pair) == 1,
            f"{path} — vérifier la couverture {pair[0]} et son lien vers {pair[1]}",
        )
    if not prefix:
        urls = re.findall(r"\[Télécharger le PDF\]\(([^)]+)\)", text)
        require(
            sorted(urls) == sorted(url for _, url in expected),
            f"{path} — tableau des téléchargements incomplet ou incorrect",
        )


def check_bank(bank, books):
    guide = next(name for name, v in books.items() if "learning_assessment" in v)
    require(bank["cases"], "Banque AGILAB vide")
    for case in bank["cases"]:
        prompt = case["student_prompt"]
        check_links(case["case_id"], prompt, books)
        require(
            any(
                link.startswith(BASE + guide + "#page=")
                for link in LINK.findall(prompt)
            ),
            f"{case['case_id']} — lien direct du guide absent",
        )


def verify(root=None, commit=None, outputs=None, published=False):
    if commit:
        rev = (
            git("rev-parse", "--verify", "--end-of-options", commit + "^{commit}")
            .decode()
            .strip()
        )
        paths = git("ls-tree", "-rz", "--name-only", rev).decode().split("\0")

        def read(name):
            return git("cat-file", "blob", rev + ":" + name)
    else:
        root = Path(root or ".").resolve()
        paths = (
            subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
            .decode()
            .split("\0")
        )

        def read(name):
            path = root / name
            if outputs and path in outputs:
                return outputs[path]
            return path.read_bytes()

    items = json.loads(read(MANIFEST))["books"]
    books = {b["pdf"]: b for b in items}
    pdfs = {
        PurePosixPath(p).name
        for p in paths
        if PurePosixPath(p).parent == PurePosixPath("livres") and p.endswith(".pdf")
    }
    require(
        len(books) == len(items) >= 6 and pdfs == set(books),
        "Liste des PDF incohérente avec l’inventaire",
    )
    for name, b in books.items():
        data = read("livres/" + name)
        if published:
            remote = subprocess.check_output(
                [
                    "curl",
                    "--fail",
                    "--silent",
                    "--show-error",
                    "--max-time",
                    "45",
                    BASE + name,
                ]
            )
            require(
                remote == data,
                f"{name} — téléchargement public différent du fichier vérifié",
            )
        require(
            data.startswith(b"%PDF-")
            and hashlib.sha256(data).hexdigest() == b["sha256"],
            f"{name} — PDF absent ou empreinte incorrecte",
        )
        require(
            "livres/" + b["preview"]["path"] in paths, f"{name} — couverture absente"
        )
    for path in ["README.md", "livres/README.md"]:
        check_index(path, read(path).decode(), books)
    for path in paths:
        if path.lower().endswith((".md", ".html")):
            check_links(path, read(path).decode(), books)
    bank = json.loads(read(BANK))
    check_bank(bank, books)
    print(
        f"{len(items)} PDF vérifiés, deux index et {len(bank['cases'])} liens AGILAB."
    )


def install():
    hooks = Path(git("rev-parse", "--git-path", "hooks").decode().strip())
    hook = hooks / "pre-push"
    require(
        not hook.exists() and not hook.is_symlink(),
        f"Contrôle déjà présent dans {hook}. Aucune modification.",
    )
    require(
        subprocess.run(
            ["git", "config", "--get", "core.hooksPath"], stdout=subprocess.DEVNULL
        ).returncode
        == 1,
        "Chemin de hooks personnalisé. Conserver la configuration existante.",
    )
    hooks.mkdir(exist_ok=True)
    with hook.open("xb") as f:
        f.write(Path(__file__).read_bytes())
    hook.chmod(0o755)
    print(f"Contrôle installé dans {hook}")


def main():
    if Path(sys.argv[0]).name == "pre-push":
        for line in sys.stdin:
            _, sha, ref, _ = line.split()
            if ref == "refs/heads/main" and sha.strip("0"):
                verify(commit=sha)
        return
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--public",
        action="store_true",
        help="Comparer les six téléchargements publics avec les PDF locaux",
    )
    group.add_argument("--commit", help="Contrôler un commit précis")
    group.add_argument(
        "--install-hook",
        action="store_true",
        help="Installer le contrôle dans ce dépôt",
    )
    args = parser.parse_args()
    if args.install_hook:
        install()
    else:
        verify(commit=args.commit, published=args.public)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"Contrôle des PDF interrompu — {error}")
