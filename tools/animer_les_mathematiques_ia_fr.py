"""Construire les quatre animations pédagogiques à partir des données du guide."""

from functools import lru_cache
from io import BytesIO
from math import cos, sin, tau, sqrt, radians
from pathlib import Path
from statistics import mean, pvariance
import argparse
import random

import matplotlib
from PIL import Image, ImageDraw, ImageFont

SORTIES = [
    "svm_des_anneaux_au_plan_separateur_fr.gif",
    "k_moyennes_deux_initialisations_six_delais_fr.gif",
    "acp_rotation_de_l_axe_et_variance_projetee_fr.gif",
    "echantillonnage_precision_et_biais_de_collecte_fr.gif",
]
LIVRES = Path(__file__).resolve().parents[1] / "livres"
ENCRE = "#10283f"
VERT = "#00645e"
BLEU = "#205488"
ROUX = "#ab3d12"
GRIS = "#304960"
CLAIR = "#c7d7e1"
FOND = "#f3f8fa"


@lru_cache(maxsize=30)
def police(taille, gras):
    fichier = "DejaVuSans-Bold.ttf" if gras else "DejaVuSans.ttf"
    return ImageFont.truetype(
        str(Path(matplotlib.get_data_path()) / "fonts" / "ttf" / fichier), taille
    )


def texte(d, x, y, s, t=20, c=ENCRE, b=False, align="lm"):
    options = dict(font=police(t, b), anchor=align)
    box = d.textbbox((x, y), s, **options)
    assert 0 <= box[0] and box[2] < 960 and 0 <= box[1] and box[3] < 562, (s, box)
    d.text((x, y), s, fill=c, **options)


def page(rep, titre, note):
    im = Image.new("RGB", (960, 562), FOND)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((34, 16, 41, 39), 3, fill=VERT)
    texte(d, 55, 28, rep, 17, VERT, True)
    texte(d, 34, 75, titre, 31, ENCRE, True)
    d.rounded_rectangle((24, 108, 936, 480), 18, fill="white", outline=CLAIR, width=2)
    d.line((36, 495, 924, 495), fill=CLAIR, width=2)
    texte(d, 36, 526, note, 19, GRIS)
    return im, d


def dec(v, p=2):
    return f"{v:.{p}f}".replace(".", ",")


def point(d, x, y, c, r=8, losange=False):
    if losange:
        d.polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], fill=c)
    else:
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def anneaux(i):
    # Projection oblique d'un vrai relèvement en trois dimensions.
    q = min(i / 26, 1)
    h = q * q * (3 - 2 * q)
    im, d = page(
        "SVM   ·   PAGES 175 À 178",
        "Une hauteur pour séparer deux anneaux",
        "La hauteur finale vaut le carré du rayon. Le plan médian donne un rayon de √5.",
    )

    def vue(x, y, z):
        return 277 + 60 * (0.91 * x - 0.415 * y), 390 + 17 * (
            0.415 * x + 0.91 * y
        ) - 25 * z

    def cercle(r, z):
        return [
            vue(r * cos(tau * k / 120), r * sin(tau * k / 120), z) for k in range(121)
        ]

    for v in range(-3, 4):
        for a, b in (((-3, v, 0), (3, v, 0)), ((v, -3, 0), (v, 3, 0))):
            d.line([vue(*a), vue(*b)], fill=CLAIR, width=1)
    for r in (1, 3):
        d.line(cercle(r, 0), fill=CLAIR, width=2)
        for k in range(4):
            x, y = r * cos(k * tau / 4), r * sin(k * tau / 4)
            d.line([vue(x, y, 0), vue(x, y, h * r * r)], fill="#96acbb", width=2)
    if i >= 27:
        plan = [vue(x, y, 5) for x, y in ((-3, -3), (-3, 3), (3, 3), (3, -3))]
        d.polygon(plan, fill="#e4eefb", outline=BLEU, width=2)
        d.line(cercle(sqrt(5), 5), fill=BLEU, width=3)
    for r, c in [(1, VERT), (3, ROUX)]:
        d.line(cercle(r, h * r * r), fill=c, width=3)
        for k in range(4):
            point(
                d,
                *vue(r * cos(k * tau / 4), r * sin(k * tau / 4), h * r * r),
                c,
                9,
                r == 3,
            )
    d.line((536, 139, 536, 448), fill=CLAIR, width=2)
    texte(d, 573, 156, "Hauteur finale   z = x² + y²", 21, ENCRE, True)
    for j, (r, c) in enumerate(((3, ROUX), (1, VERT))):
        y = 215 + 57 * j
        point(d, 586, y, c, 10, r == 3)
        texte(d, 616, y, f"Rayon {r}    z = " + dec(h * r * r), 21, c, True)
    texte(
        d,
        573,
        344,
        "Où placer le plan ?" if i < 27 else "Plan à la hauteur 5",
        22,
        BLEU,
        True,
    )
    texte(
        d,
        573,
        391,
        "Au départ, tout est à plat."
        if not i
        else "L’écart se creuse."
        if i < 26
        else "Deux marges égales à 4."
        if i == 27
        else "Les niveaux sont 1 et 9.",
        20,
        GRIS,
    )
    if i >= 27:
        texte(d, 573, 433, "Rayon frontière   √5 ≈ 2,24", 20, ENCRE, True)
    return im


def groupes(i):
    im, d = page(
        "K-MOYENNES   ·   PAGES 239 ET 240",
        "Deux départs, deux résultats stables",
        "Les triangles indiquent les centres. Le trait vertical est leur milieu. Délais en ms.",
    )
    f = min(1, max(0, (i - 4) / 18))
    xs = (1, 2, 6, 7, 13, 14)

    def x(v):
        return 73 + 57 * v

    for j, (nom, a, b) in enumerate((("A", 1, 6), ("B", 6, 13))):
        y = 226 + 173 * j
        g = [z for z in xs if 2 * z <= a + b]
        h = list(xs[len(g) :])
        u = a + f * (mean(g) - a)
        v = b + f * (mean(h) - b)
        milieu = (u + v) / 2
        perte = sum(min((z - u) ** 2, (z - v) ** 2) for z in xs)
        texte(
            d,
            60,
            y - 77,
            f"Essai {nom}    ·    centres {dec(u)} et {dec(v)}",
            21,
            ENCRE,
            True,
        )
        texte(
            d,
            895,
            y - 77,
            "Coût   " + dec(perte) + " ms²",
            21,
            VERT if j else ROUX,
            True,
            "rm",
        )
        d.line((70, y, x(milieu), y), fill="#a2d4c8", width=5)
        d.line((x(milieu), y, 892, y), fill="#f3bea4", width=5)
        d.line((x(milieu), y - 44, x(milieu), y + 46), fill=GRIS, width=2)
        for centre, c in [(u, VERT), (v, ROUX)]:
            p = x(centre)
            d.polygon([(p - 12, y - 44), (p + 12, y - 44), (p, y - 21)], fill=c)
        for z in xs:
            point(d, x(z), y, VERT if z <= milieu else ROUX, 10, z > milieu)
            texte(d, x(z), y + 33, str(z), 19, ENCRE, False, "mm")
    d.line((58, 292, 899, 292), fill=CLAIR, width=2)
    return im


def projection(i):
    angle = -45 + 3 * i
    a = radians(angle)
    u, v = cos(a), sin(a)
    im, d = page(
        "ACP   ·   PAGES 38, 40 ET 241",
        "Quel axe conserve le plus de variance ?",
        "La variance totale vaut 5. À 45°, les écarts opposés entre capteurs se compensent.",
    )
    xy = [(-2, -1), (-1, -2), (1, 2), (2, 1)]

    def vue(x, y):
        return 268 + 55 * x, 296 - 55 * y

    for t in range(-3, 4):
        for a1, b1 in (((-3, t), (3, t)), ((t, -3), (t, 3))):
            d.line([vue(*a1), vue(*b1)], fill=CLAIR, width=2 if t == 0 else 1)
    d.line([vue(-3.13 * u, -3.13 * v), vue(3.13 * u, 3.13 * v)], fill=BLEU, width=4)
    valeurs = []
    for x, y in xy:
        z = x * u + y * v
        valeurs.append(z)
        p, q = vue(x, y), vue(z * u, z * v)
        d.line((p, q), fill="#8ca7b5", width=2)
        point(d, *p, VERT, 9)
        point(d, *q, ROUX, 9, True)
    var = pvariance(valeurs)
    assert abs(var - (2.5 + 4 * u * v)) < 1e-10
    texte(d, 514, 159, f"Angle de l’axe   {angle}°", 24, BLEU, True)
    texte(d, 514, 224, "Variance projetée   " + dec(var), 21, ENCRE, True)
    # La graduation indique le maximum théorique, 4,5 sur 5.
    d.rounded_rectangle((515, 266, 870, 289), 8, fill=CLAIR)
    d.rounded_rectangle((515, 266, 515 + 355 * var / 5, 289), 8, fill=BLEU)
    d.line((835, 258, 835, 297), fill=ENCRE, width=3)
    texte(d, 514, 324, dec(100 * var / 5, 1) + " % de la variance", 22, ENCRE, True)
    texte(d, 514, 362, "Maximum de 90 % à 45°", 19, VERT, True)
    for k, (nom, c) in enumerate([("Mesure", VERT), ("Projection", ROUX)]):
        point(d, 529 + 158 * k, 408, c, 9, k == 1)
        texte(d, 550 + 158 * k, 408, nom, 19, c, True)
    return im


def collecte(i):
    n = (2, 4, 8, 16, 32, 64, 128, 256, 512)[i]
    im, d = page(
        "ÉCHANTILLONNAGE   ·   PAGES 171 ET 259",
        "Plus de mesures, moins de biais ?",
        "Le trait bleu marque la cible de 16 ms. Les points sont décalés en hauteur pour la lecture.",
    )

    def x(v):
        return 35 + 20 * v

    texte(d, 54, 143, f"80 moyennes de {n} mesures", 21, ENCRE, True)
    texte(d, 900, 143, "Nuit  80 %     /     Pointe  20 %", 19, GRIS, True, "rm")
    for j, (titre, c) in enumerate([("Trafic entier", VERT), ("Nuit seule", ROUX)]):
        y = 272 + 137 * j
        rng = random.Random(310 + j)
        mesures = []
        for _ in range(80):
            lectures = []
            for _ in range(512):
                centre = 10 if j or rng.random() < 0.8 else 40
                lectures.append(centre + rng.choice((-2, 2)))
            mesures.append(mean(lectures[:n]))
        texte(d, 54, y - 81, titre, 21, c, True)
        texte(
            d,
            900,
            y - 81,
            "Moyenne des points   " + dec(mean(mesures)) + " ms",
            18,
            GRIS,
            False,
            "rm",
        )
        d.line((129, y, 893, y), fill=CLAIR, width=2)
        for k, val in enumerate(mesures):
            point(d, x(val), y - 6 - (k % 7) * 7, c, 4, j == 1)
    for y in range(208, 415, 11):
        d.line((x(16), y, x(16), y + 6), fill=BLEU, width=3)
    texte(d, x(16) + 10, 290, "Cible", 16, BLEU, True)
    for v in (6, 10, 16, 22, 28, 34, 40):
        texte(d, x(v), 441, f"{v} ms", 17, BLEU if v == 16 else GRIS, True, "mm")

    return im


def animations():
    for nom, fonction, n, pas in zip(
        SORTIES,
        (anneaux, groupes, projection, collecte),
        (28, 23, 61, 9),
        (130, 160, 110, 900),
        strict=True,
    ):
        frames = [fonction(i) for i in range(n)]
        for k, frame in enumerate(frames):
            dessin = ImageDraw.Draw(frame)
            texte(dessin, 923, 29, f"{k + 1:02d} / {n}", 17, ENCRE, True, "rm")
            dessin.line((36, 495, 36 + 888 * k / (n - 1), 495), fill=VERT, width=4)
        durees = [pas] * n
        durees[0] = 1300
        durees[-1] = 3200
        if fonction == projection:
            durees[30] = 2100
        elif fonction == anneaux:
            durees[26] = 1100
        buf = BytesIO()
        frames[0].save(
            buf,
            format="GIF",
            save_all=True,
            append_images=frames[1:],
            loop=0,
            duration=durees,
            disposal=1,
            optimize=True,
        )
        data = buf.getvalue()
        with Image.open(BytesIO(data)) as gif:
            assert gif.n_frames >= n - 5 and gif.size == (960, 562)
            for k in range(gif.n_frames):
                gif.seek(k)
                gif.load()
        yield nom, data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        action="store_true",
        help="Actualiser les quatre fichiers GIF du guide",
    )
    opts = parser.parse_args()
    for nom, data in animations():
        dest = LIVRES / nom
        if opts.write:
            dest.write_bytes(data)
        assert dest.read_bytes() == data, nom
        print(nom, len(data))
