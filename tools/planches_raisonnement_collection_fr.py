"""Neuf raisonnements graphiques pour les six volumes de la collection."""
from math import sqrt
from html import escape

if __package__:
    from .petits_schemas_raisonnement_fr import (
        Dessin, ENCRE, VERT, BRIQUE, BLEU, GRIS, EAU, SABLE, CLAIR, BLANC,
    )
else:
    from petits_schemas_raisonnement_fr import (
        Dessin, ENCRE, VERT, BRIQUE, BLEU, GRIS, EAU, SABLE, CLAIR, BLANC,
    )

GRILLE = "#c8d8df"
AZUR = "#e7eefb"


class Planche(Dessin):
    """Les coordonnées des tracés suivent les valeurs du chapitre."""

    def svg(self, titre, description):
        return ("\n".join([
            '<svg xmlns="http://www.w3.org/2000/svg" xml:lang="fr" width="640" height="460" '
            'viewBox="0 0 640 460" role="img" aria-labelledby="titre explication">',
            f'<title id="titre">{escape(titre)}</title>',
            f'<desc id="explication">{escape(description)}</desc>',
            '<rect width="640" height="460" fill="white"/>',
            '<g font-family="Arial, Helvetica, sans-serif">',
            *self.objets, "</g>", "</svg>", "",
        ])).encode("utf-8")

    def titre(self, texte, y=29):
        self.texte(16, y, texte, ENCRE, 22, "start")

    def fin(self, ligne1, ligne2):
        self.cadre(8, 382, 624, 72, EAU, 10)
        self.texte(320, 411, ligne1, VERT, 21)
        self.texte(320, 438, ligne2, ENCRE, 18, gras=False)

    def aire(self, points, fond, bord="none"):
        pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        self.objets.append(f'<polygon points="{pts}" fill="{fond}" stroke="{bord}" stroke-width="2"/>')

    def ligne(self, points, couleur=VERT, largeur=3, pointille=False):
        self.courbe("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in points),
                    couleur, largeur, pointille)

    def losange(self, x, y, couleur=BRIQUE, r=8):
        self.aire([(x, y-r), (x+r, y), (x, y+r), (x-r, y)], BLANC, couleur)


def palmares():
    d = Planche()
    d.titre("Deux prépas fictives · 100 candidats chacune")
    d.cadre(105, 50, 16, 16, VERT, 2)
    d.cadre(326, 50, 16, 16, BLEU, 2)
    d.texte(200, 65, "Bases solides", VERT, 18)
    d.texte(428, 65, "Bases fragiles", BLEU, 18)
    d.texte(565, 65, "Admis", ENCRE, 18)
    # Une colonne représente dix élèves. Le carré plein indique une admission.
    for y, nom, solides, admis, autres in [(82, "A", 80, 60, 4), (151, "B", 20, 16, 20)]:
        d.texte(39, y+32, nom, ENCRE, 25)
        for i in range(100):
            fort = i < solides
            succes = i < admis if fort else i-solides < autres
            couleur = VERT if fort else BLEU
            x = 81 + 21*(i//5)
            if succes:
                d.cadre(x, y+10*(i % 5), 17, 8, couleur, 1)
            else:
                d.cadre(x, y+10*(i % 5), 17, 8, EAU if fort else AZUR, 1)
        d.texte(564, y+33, f"{admis+autres} %", ENCRE, 25)
    d.texte(320, 226, "Chaque case vaut un candidat. Les cases foncées sont les admis.", GRIS, 17, gras=False)
    d.trait(18, 245, 622, 245, GRILLE, 2)
    d.titre("À préparation initiale comparable", 277)
    for y, nom, a, b, couleur in [(314, "Bases solides", "60 / 80 = 75 %", "16 / 20 = 80 %", VERT),
                                  (354, "Bases fragiles", "4 / 20 = 20 %", "20 / 80 = 25 %", BLEU)]:
        d.texte(18, y, nom, couleur, 18, "start")
        d.texte(260, y, "A   "+a, ENCRE, 18)
        d.fleche(355, y-6, 404, y-6, couleur)
        d.texte(516, y, "B   "+b, couleur, 18)
    d.fin("A arrive en tête au total, B dans chaque groupe.",
          "Avec autant d’élèves de chaque niveau, A obtient 47,5 % et B 52,5 %.")
    return d


def reservation():
    d = Planche()
    d.titre("Même silence du côté du client")
    d.texte(620, 29, "Temps ↓", GRIS, 17, "end")
    for x, gauche in [(12, True), (332, False)]:
        d.cadre(x, 49, 296, 322, CLAIR)
        d.texte(x+148, 77, "Demande perdue" if gauche else "Réponse perdue", ENCRE, 20)
        a, b = x+48, x+247
        for u, nom in [(a, "Client"), (b, "Serveur")]:
            d.texte(u, 110, nom, GRIS, 17)
            d.trait(u, 121, u, 333, GRIS, 1.6)
        d.texte(x+144, 136, "Requête 42", VERT, 16)
        d.fleche(a, 134, x+166 if gauche else b, 156 if gauche else 170)
        if not gauche:
            d.point(b, 175, VERT, 6)
            d.texte(b-12, 187, "1 réservation", VERT, 16, "end")
            d.fleche(b, 195, x+134, 220, BLEU)
        px, py = (x+174, 158) if gauche else (x+126, 222)
        for signe in (-1, 1):
            d.trait(px-7, py-7*signe, px+7, py+7*signe, BRIQUE, 4)
        d.trait(x+24, 242, x+272, 242, BRIQUE, 2, True)
        d.cadre(x+76, 228, 145, 28, SABLE)
        d.texte(x+148, 248, "Délai écoulé", BRIQUE, 16)
        d.texte(x+150, 278, "Même n° 42", VERT, 16)
        d.fleche(a, 274, b, 308)
        d.point(b, 310, VERT, 5, not gauche)
        d.texte(x+148, 354, "Le serveur réserve." if gauche else "Il retrouve le résultat.", VERT, 18)
    d.fin("Une seule réservation dans les deux cas",
          "Le serveur conserve le numéro 42 et son résultat en une seule opération.")
    return d


def file_attente():
    d = Planche()
    d.titre("Une rafale de 30 Mbit/s pendant 2 s")
    d.texte(622, 29, "Sortie à 10 Mbit/s", BLEU, 18, "end")
    # Même unité sur les deux courbes, deux lectures de leur écart.
    def xy(t, m):
        return 84+83*t, 313-3.85*m

    d.aire([xy(0, 0), xy(2, 60), xy(6, 60)], EAU)
    for m in (0, 20, 40, 60):
        d.trait(*xy(0, m), *xy(6, m), GRILLE, 1.4)
        d.texte(65, xy(0, m)[1]+6, m, GRIS, 17, "end")
    for t in range(7):
        x, y = xy(t, 0)
        d.trait(x, y, x, xy(t, 60)[1], GRILLE, 1.2, True)
        d.texte(x, y+25, t, GRIS, 17)
    d.texte(20, 61, "Mbit cumulés", GRIS, 17, "start")
    d.texte(622, 339, "s", GRIS, 17, "end")
    d.ligne([xy(0, 0), xy(2, 60), xy(6, 60)], VERT, 4)
    d.ligne([xy(0, 0), xy(6, 60)], BLEU, 4, True)
    d.texte(364, 65, "Entrées", VERT, 18)
    d.texte(497, 218, "Sorties", BLEU, 18)
    d.fleche(*xy(2, 20), *xy(2, 60), BRIQUE)
    d.fleche(250, 96, 582, 96, BRIQUE)
    d.trait(582, 84, 582, 104, BRIQUE, 1.8)
    d.cadre(353, 106, 95, 31, SABLE)
    d.texte(400, 128, "4 s", BRIQUE, 19)
    d.texte(262, 178, "40 Mbit", BRIQUE, 18, "start")
    for t, m in [(2, 60), (2, 20), (6, 60)]:
        d.point(*xy(t, m), BRIQUE, 5, True)
    d.texte(320, 366, "File vide au départ · service continu, dans l’ordre et sans perte", GRIS, 17, gras=False)
    d.fin("À 2 s, il reste 60 − 20 = 40 Mbit à transmettre.",
          "Le dernier bit sort à 6 s. Son attente vaut 40 ÷ 10 = 4 s.")
    return d


def routage():
    d = Planche()
    d.titre("Destination D · chaque flèche donne le prochain saut")
    # A—B coûte 1, B—D coûte 1 avant la coupure, A—D coûte 5.
    for i, (titre, note) in enumerate([
        ("Avant la panne", "A paie 1 + 1 via B"),
        ("Seul B est à jour", "A et B se renvoient le paquet"),
        ("A est à jour aussi", "B paie 1 + 5 via A"),
    ]):
        y = 104 + 111*i
        c = BRIQUE if i == 1 else VERT
        d.cadre(8, y-56, 624, 103, SABLE if i == 1 else CLAIR, 9)
        d.texte(24, y-13, titre, c, 20, "start")
        d.texte(24, y+18, note, ENCRE, 17, "start", False)
        a, b, z = 322, 453, 590
        d.courbe(f"M{a} {y} Q456 {y-86} {z} {y}", GRIS, 1.6, True)
        if i == 2:
            d.courbe(f"M{a} {y} Q456 {y-86} {z} {y}", VERT, 3.5)
            d.fleche(552, y-21, 572, y-11, VERT)
        d.cadre(442, y-54, 29, 22, BLANC, 4)
        d.texte(456, y-37, "5", GRIS, 16)
        if i == 1:
            d.fleche(a+18, y-7, b-18, y-7, c)
            d.fleche(b-18, y+7, a+18, y+7, c)
        elif i == 2:
            d.fleche(b-18, y, a+18, y, c)
        else:
            d.fleche(a+18, y, b-18, y, c)
        d.texte(388, y+32, "1", GRIS, 17)
        if i:
            d.trait(b+19, y, z-19, y, GRIS, 1.5, True)
            d.courbe(f"M512 {y-9}l18 18 M512 {y+9}l18 -18", BRIQUE, 4)
        else:
            d.fleche(b+18, y, z-18, y, c)
            d.texte(521, y+32, "1", GRIS, 17)
        for x, nom in [(a, "A"), (b, "B"), (z, "D")]:
            d.point(x, y, ENCRE if x != z else VERT, 17)
            d.texte(x, y+6, nom, BLANC, 18)
    d.fin("Chaque choix est optimal sur sa propre carte.",
          "Pendant la mise à jour, A et B ont deux cartes différentes.")
    return d


def markov():
    d = Planche()
    d.titre("Deux lois pour la disponibilité au pas suivant")
    for x, stable, formule in [(62, .8, "0,4 + 0,5 d"), (374, .5, "1 − d")]:
        def xy(a, b):
            return x+216*a, 299-216*b

        d.texte(x+108, 61, "f(d) = "+formule, ENCRE, 21)
        d.cadre(x, 83, 216, 216, CLAIR, 0)
        for t in (0, .5, 1):
            d.trait(*xy(t, 0), *xy(t, 1), GRILLE, 1.5)
            d.trait(*xy(0, t), *xy(1, t), GRILLE, 1.5)
        d.texte(x-15, 90, "1", GRIS, 16)
        d.texte(x-30, 190, "f(d)", GRIS, 17)
        d.texte(x+108, 321, "d", GRIS, 17)
        d.texte(x, 320, "0", GRIS, 16)
        d.texte(x+216, 320, "1", GRIS, 16)
        d.trait(*xy(0, 0), *xy(1, 1), GRIS, 2, True)
        f = (lambda t: .4+.5*t) if stable == .8 else (lambda t: 1-t)
        d.trait(*xy(0, f(0)), *xy(1, f(1)), BLEU, 4)
        # Reporter la sortie en abscisse en passant par la diagonale.
        t = 0
        for _ in range(4 if stable == .8 else 2):
            u = f(t)
            for a, b in [((t, t), (t, u)), ((t, u), (u, u))]:
                d.trait(*xy(*a), *xy(*b), BRIQUE, 2.7)
                if abs(t-u) > .14:
                    d.fleche(*xy(*a), *xy((a[0]+b[0])/2, (a[1]+b[1])/2), BRIQUE)
            t = u
        d.point(*xy(stable, stable), VERT, 6)
        if stable == .8:
            d.trait(x+148, 112, x+165, 121, VERT, 1.6)
        d.texte(x+(130 if stable == .8 else 139), 115 if stable == .8 else 196, "0,8" if stable == .8 else "0,5", VERT, 18)
        d.texte(x+108, 354, "0 → 0,4 → 0,6 → 0,7 → …" if stable == .8 else "0 → 1 → 0 → 1 → …", BRIQUE, 19)
    d.fin("Sur la diagonale, la disponibilité reste la même.",
          "Depuis 0, suivez les flèches. Seule la trajectoire de gauche converge.")
    return d


def integrale():
    d = Planche()
    d.titre("Un intervalle qui rétrécit près d’une singularité")
    d.texte(316, 63, "Pour x > 1, on isole la partie 1 / (t − 1) de 1 / ln t.", GRIS, 18, gras=False)
    # Deux aires sous la même hyperbole, puis une dilatation des abscisses.
    for x, v in [(54, 1.4), (366, 1.1)]:
        def xy(h, y):
            return x+236*h, 299-15*y
        a, b = v-1, v*v-1
        pts = [(a+(b-a)*i/72) for i in range(73)]
        d.aire([xy(a, 0), *(xy(t, 1/t) for t in pts), xy(b, 0)], "#84cfc2", VERT)
        d.ligne([xy(i/500, 500/i) for i in range(40, 501)], ENCRE)
        d.trait(x, 103, x, 299, BRIQUE, 2, True)
        d.trait(x, 299, x+247, 299, GRIS, 2)
        d.texte(x+141, 107, f"x = {v}".replace(".", ","), BLEU, 21)
        d.texte(x+144, 145, "Aire = ln "+str(round(1+v, 1)).replace(".", ","), VERT, 18)
        d.texte(x-9, 322, "1", BRIQUE, 17)
        for h, mot in [(a, "x"), (b, "x²")]:
            d.texte(xy(h, 0)[0], 322, mot, ENCRE, 17)
        d.texte(x+251, 304, "t", GRIS, 17)
    d.texte(320, 360, "Rapport des distances à 1       (x² − 1) / (x − 1) = x + 1", BLEU, 20)
    d.fin("L’aire vaut ln(x + 1) et tend vers ln 2.",
          "L’écart entre les intégrandes est borné. Son intégrale tend vers 0.")
    return d


def marge():
    d = Planche()
    d.titre("Deux façons de placer la frontière entre 1 et 3")
    # Même transformation z=r² dans les deux vues. Le petit segment mis
    # en évidence sur l’axe des rayons est exactement la couronne de droite.
    def xy(r, z):
        return 55+r*89, 306-24*z

    a, b = 2, sqrt(5)
    d.cadre(xy(a, 0)[0], 82, 89*(b-a), 224, SABLE, 0)
    for z in (1, 4, 5, 9):
        x, y = xy(0, z)
        d.trait(x, y, *xy(3, z), GRILLE, 1)
        d.texte(x-13, y+5, z, GRIS, 16, "end")
    d.trait(*xy(0, 0), *xy(0, 9.5), GRIS, 1.8)
    d.trait(*xy(0, 0), *xy(3.12, 0), GRIS, 1.8)
    d.texte(49, 64, "z = r²", ENCRE, 18)
    d.texte(346, 312, "r", ENCRE, 17)
    d.ligne([xy(i/40, (i/40)**2) for i in range(121)], ENCRE, 3.5)
    for r, c, pt in [(a, BLEU, True), (b, VERT, False)]:
        d.ligne([xy(0, r*r), xy(r, r*r), xy(r, 0)], c, 2.8, pt)
    d.point(*xy(1, 1), ENCRE, 6)
    d.losange(*xy(3, 9), ENCRE)
    for r, mot, c in [(1, "1", ENCRE), (2, "2", BLEU), (b, "√5", VERT), (3, "3", ENCRE)]:
        d.texte(xy(r, 0)[0]+(-5 if r == 2 else 7 if r == b else 0), 330, mot, c, 18)
    cx, cy = 491, 190
    for r, fond, bord in [(b, "#f7ca99", VERT), (2, BLANC, BLEU)]:
        style = ' stroke-dasharray="6 4"' if r == 2 else ""
        d.objets.append(f'<circle cx="{cx}" cy="{cy}" r="{r*42:.2f}" fill="{fond}" stroke="{bord}" stroke-width="2.5"{style}/>')
    for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        d.point(cx+42*dx, cy+42*dy, ENCRE, 5)
        d.losange(cx+126*dx, cy+126*dy, ENCRE)
    d.texte(cx, cy+5, "O", GRIS, 16)
    d.texte(cx-63, 53, "Plan (x, y)", GRIS, 17)
    d.texte(cx+76, 80, "r = 2,1", BRIQUE, 18)
    d.trait(cx+65, 89, cx+63, 122, BRIQUE, 1.8)
    d.point(cx+2.1*42/sqrt(2), cy-2.1*42/sqrt(2), BRIQUE, 5)
    d.point(*xy(2.1, 4.41), BRIQUE, 5)
    d.texte(168, 364, "Milieu des rayons   r = 2", BLEU, 18)
    d.texte(466, 364, "Milieu des hauteurs   z = 5", VERT, 18)
    d.fin("Dans la couronne, les deux classements divergent.",
          "À r = 2,1, le rayon dépasse 2 mais la hauteur 4,41 reste sous 5.")
    return d


def projection():
    d = Planche()
    d.titre("Trois écarts verticaux, un seul vecteur")
    d.texte(162, 68, "Délai (ms) selon x", GRIS, 18)
    d.texte(473, 68, "Triplets de prévisions", GRIS, 18)
    def xy(t, valeur):
        return 58+100*(t-1), 298-34*(valeur-10)
    for valeur in (10, 12, 14, 16):
        d.trait(*xy(1, valeur), *xy(3, valeur), GRILLE, 1.5)
        d.texte(42, xy(1, valeur)[1]+6, valeur, GRIS, 16, "end")
    d.ligne([xy(1, 12), xy(3, 16)], BLEU, 3)
    for t, valeur in enumerate([11, 16, 15], 1):
        attendu = 2*t+10
        x, y = xy(t, valeur)
        d.trait(x, y, *xy(t, attendu), BRIQUE, 4)
        d.point(*xy(t, attendu), BLEU, 5, True)
        d.point(x, y, BRIQUE, 6)
        d.texte(x+15, (y+xy(t, attendu)[1])/2+6, f"{valeur-attendu:+}".replace("-", "−"), BRIQUE, 17, "start")
        d.texte(x, 321, t, GRIS, 17)
    d.texte(166, 353, "Droite   y = 2x + 10", BLEU, 18)
    d.trait(315, 69, 315, 356, GRILLE, 2)
    d.aire([(327, 302), (395, 202), (624, 202), (556, 302)], AZUR, BLEU)
    d.texte(464, 284, "Plan des prévisions", BLEU, 17)
    d.trait(407, 239, 407, 122, BRIQUE, 4)
    d.trait(407, 239, 551, 239, BLEU, 3)
    d.trait(407, 122, 551, 239, GRIS, 2.7, True)
    d.courbe("M407 225h14v14", ENCRE, 2)
    d.texte(373, 186, "r", BRIQUE, 21)
    d.texte(474, 230, "h", BLEU, 20)
    d.texte(532, 173, "r − h", GRIS, 19)
    d.point(407, 122, BRIQUE, 6)
    d.point(407, 239, BLEU, 5, True)
    d.losange(551, 239, BLEU)
    d.texte(473, 106, "Mesures (11, 16, 15)", BRIQUE, 18)
    d.texte(476, 353, "Projection (12, 14, 16)", BLEU, 18)
    d.fin("Pythagore donne   ‖r − h‖² = 6 + ‖h‖².",
          "Changer de droite déplace le pied de h dans le plan. L’erreur augmente.")
    return d


def gradient():
    d = Planche()
    d.titre("Deux chemins remontent de la perte à chaque entrée")
    d.texte(20, 66, "Erreurs", GRIS, 18, "start")
    d.texte(302, 66, "Dérivées locales en (2, 3)", GRIS, 18)
    d.texte(611, 66, "Gradient", GRIS, 18, "end")
    for y, sortie, valeur in [(123, "u + 2v", 4), (288, "u × v", 6)]:
        d.cadre(16, y-38, 110, 76, CLAIR)
        d.texte(71, y-8, sortie, ENCRE, 19)
        d.texte(71, y+22, f"e = {valeur}", ENCRE, 19)
    for y, variable, produit, total, c, fond in [
        (123, "u", "4 × 1 + 6 × 3", 22, VERT, EAU),
        (288, "v", "4 × 2 + 6 × 2", 20, BLEU, AZUR),
    ]:
        d.cadre(426, y-40, 196, 81, fond)
        d.texte(524, y-9, produit, ENCRE, 18)
        d.texte(524, y+22, f"∂L/∂{variable} = {total}", c, 21)
    d.fleche(130, 113, 419, 113, VERT)
    d.fleche(130, 298, 419, 298, BLEU)
    d.fleche(130, 276, 419, 134, VERT)
    d.trait(249, 192, 300, 218, BLANC, 10)
    d.fleche(130, 134, 419, 276, BLEU)
    for x, y, mot, c in [(274, 113, "× 1", VERT), (274, 298, "× 2", BLEU),
                         (191, 246, "× 3", VERT), (191, 164, "× 2", BLEU)]:
        d.cadre(x-22, y-15, 44, 30, BLANC)
        d.texte(x, y+6, mot, c, 18)
    d.texte(320, 357, "Pour chaque entrée, multipliez les pentes de sa colonne par les erreurs.", ENCRE, 17)
    d.fin("Jᵀe = (22, 20)   alors que   Je = (16, 24).",
          "Au point (1, 2), J est symétrique. Ce test seul aurait masqué l’erreur.")
    return d


def planches():
    def placer(dessin, nom, volume, page, apres, ancrage, question, lecture, suite):
        guide = dict(question=question, raisonnement=lecture, prolongement=suite)
        return (volume, page, apres, nom + "_fr.svg", guide, dessin.svg(question, lecture), ancrage)

    yield placer(
        palmares(), "palmares_et_inversion_des_taux", "parcours", 31, 4, "palmarès",
        "Une prépa peut-elle arriver en tête tout en réussissant moins bien dans chaque groupe ?",
        "Dans cet exemple fictif, 80 élèves de A sur 100 ont déjà des bases solides, contre 20 de B. "
        "Le taux global favorise A, à 64 % contre 36 %. À niveau initial comparable, B a pourtant cinq points d’avance dans chaque groupe. C’est le paradoxe de Simpson.",
        "Appliquez les taux de chaque prépa à un même mélange de candidats. Que devient l’écart ? "
        "Cette comparaison ne suffit pas à isoler l’effet de l’enseignement.")
    yield placer(
        reservation(), "reservation_deux_histoires_indiscernables", "idees", 16, 7, "confirmation",
        "Le silence du serveur indique-t-il si la réservation a été faite ?",
        "Cachez la colonne du serveur dans les deux chronologies. Le client a envoyé la même demande et n’a rien reçu. "
        "À gauche la réservation reste à faire. À droite elle existe déjà. Aucun raisonnement fondé sur ce seul silence ne permet de trancher.",
        "Renvoyez la demande avec le même identifiant unique. Le serveur doit encore pouvoir reconnaître ce numéro et restituer le résultat. Que risque-t-on si sa mémoire expire avant le second envoi ?")
    yield placer(
        file_attente(), "file_attente_deux_lectures_du_cumul", "reseaux", 63, 8, "file unique",
        "Comment lire un volume en attente et un délai sur les mêmes courbes ?",
        "Dans ce modèle continu, on suppose que la rafale dure deux secondes, puis s’arrête. "
        "À l’instant 2 s, 60 Mbit sont entrés et 20 sont sortis. Pour suivre le dernier bit, lisez horizontalement à partir de 60 Mbit. La sortie atteint ce cumul à 6 s.",
        "Si la file ne peut retenir que 30 Mbit, à quel instant déborde-t-elle ? L’excédent arrive à 20 Mbit/s. La limite est donc atteinte dès 1,5 s.")
    yield placer(
        routage(), "routage_boucle_pendant_convergence", "reseaux", 101, 9, "cartes différentes",
        "Comment deux bons calculs de chemin peuvent-ils créer une boucle ?",
        "Les coûts des liens sont les mêmes dans les deux sens. Avant la coupure de B–D, A préfère le coût 2 via B au coût direct 5. "
        "B détecte la panne le premier. Son seul chemin passe désormais par A, qui utilise encore l’ancienne carte et lui renvoie le paquet.",
        "Si A installe d’abord la route directe, la boucle disparaît. Tant que B vise encore le lien coupé, un paquet arrivé chez B peut toutefois être perdu.")
    yield placer(
        markov(), "markov_point_fixe_et_trajectoires", "ia", 23, 2, "stationnaire",
        "Un point fixe attire-t-il forcément les trajectoires ?",
        "L’abscisse donne la probabilité d’être disponible maintenant, l’ordonnée celle du pas suivant. "
        "Partez d’une panne certaine. Allez verticalement jusqu’au trait bleu, puis horizontalement jusqu’à la diagonale pour recommencer. À gauche, la distance à 0,8 est divisée par deux à chaque tour.",
        "À droite, 0,5 reste fixe mais 0 et 1 s’échangent. Avec un départ à 0,2, retrouvez les deux valeurs qui alterneront.")
    yield placer(
        integrale(), "integrale_singularite_aire_limite", "ensi", 13, 10, "ln2",
        "Pourquoi une intégrale entre deux bornes qui se rejoignent peut-elle tendre vers ln 2 ?",
        "Les deux vues gardent la même échelle. Quand x approche 1 par la droite, la bande entre x et x² se resserre mais l’hyperbole monte. "
        "Une primitive, ln|t − 1|, transforme le rapport des distances à 1 en ln(x + 1). La différence avec 1/ln t tend vers 1/2, donc son intégrale sur cette bande disparaît.",
        "À gauche de 1, x² est inférieur à x. L’ordre des bornes s’inverse et l’intégrande est négatif. Les deux signes se compensent. Que donnerait la borne x³ ?")
    yield placer(
        marge(), "svm_couronne_des_desaccords", "maths", 177, 6, "2,1",
        "Où le milieu des rayons et le milieu des hauteurs donnent-ils des réponses opposées ?",
        "Entre les rayons 1 et 3, le milieu est 2. Après transformation, les hauteurs sont 1 et 9. "
        "Le plan horizontal qui maximise la plus petite marge verticale est donc à 5. En revenant aux rayons, on obtient √5, soit environ 2,236. La bande orangée devient une couronne.",
        "Pour 2 < r < √5, le seuil radial 2 classe le signal comme fort et le seuil du SVM comme faible. Les points situés exactement sur une frontière demandent une convention.")
    yield placer(
        projection(), "regression_projection_et_pythagore", "maths", 194, 6, "6 ms",
        "Pourquoi aucune autre droite ne peut-elle réduire la somme des erreurs au carré ?",
        "Les écarts verticaux −1, 2 et −1 ms deviennent les coordonnées d’un seul vecteur r. "
        "Sa somme est nulle et son produit scalaire avec (1, 2, 3) vaut −1 + 4 − 3 = 0. Il est donc perpendiculaire au plan des prévisions. Le triangle rectangle compare la meilleure droite à toute autre.",
        "Ajoutez 1 ms aux trois prévisions. Le vecteur h vaut (1, 1, 1), de norme au carré 3. Retrouvez 9 ms² directement avec les nouveaux écarts.")
    yield placer(
        gradient(), "retropropagation_chemins_transposee", "maths", 200, 8, "22, 20",
        "Pourquoi la rétropropagation lit-elle les colonnes de la jacobienne ?",
        "Au point (2, 3), les erreurs valent 4 et 6. Pour u, remontez les deux chemins qui arrivent en haut à droite. "
        "La somme u + 2v contribue pour 4 × 1 et le produit uv pour 6 × 3. Les deux pentes viennent de la même colonne. Pour v, elles valent 2 et 2.",
        "Contrôlez le résultat en augmentant u de 0,01 à v fixé. La perte, égale à la moitié de la somme des carrés des erreurs, augmente de 0,2205, très près des 0,22 prévus.")
