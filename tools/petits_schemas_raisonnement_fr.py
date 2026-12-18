"""Petits schémas de raisonnement de la collection, avec leur ancrage dans le texte."""
from html import escape
from math import hypot, log


ENCRE = "#15344b"
VERT = "#00665e"
BRIQUE = "#a23e17"
BLEU = "#244f95"
GRIS = "#496679"
EAU = "#e0f3ef"
SABLE = "#ffecdc"
CLAIR = "#eff4f8"
BLANC = "#ffffff"


class Dessin:
    """Un dessin reste autonome quand on le télécharge depuis le cahier."""

    def __init__(self):
        self.objets = []

    def texte(self, x, y, mot, couleur=ENCRE, taille=18, ancre="middle", gras=True):
        self.objets.append(
            f'<text x="{x}" y="{y}" text-anchor="{ancre}" fill="{couleur}" '
            f'font-size="{taille}" font-weight="{700 if gras else 400}">{escape(str(mot))}</text>'
        )

    def cadre(self, x, y, largeur, hauteur, fond=CLAIR, rayon=7):
        self.objets.append(
            f'<rect x="{x}" y="{y}" width="{largeur}" height="{hauteur}" rx="{rayon}" fill="{fond}"/>'
        )

    def point(self, x, y, c=VERT, r=6, creux=False):
        self.objets.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLANC if creux else c}" stroke="{c}" stroke-width="2.5"/>'
        )

    def courbe(self, d, c=VERT, w=3, pointille=False):
        style = ' stroke-dasharray="6 6"' if pointille else ""
        self.objets.append(
            f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round"{style}/>'
        )

    def trait(self, x, y, u, v, c=VERT, w=3, pointille=False):
        self.courbe(f"M{x} {y} L{u} {v}", c, w, pointille)

    def fleche(self, x, y, u, v, c=VERT):
        h = hypot(u-x, v-y)
        a, b = (u-x)/h, (v-y)/h
        self.trait(x, y, u, v, c)
        self.courbe(f"M{u-9*a+5*b:.1f} {v-9*b-5*a:.1f} L{u} {v} L{u-9*a-5*b:.1f} {v-9*b+5*a:.1f}", c)

    def etiquette(self, x, y, w, mot, c=VERT, fond=EAU):
        self.cadre(x, y, w, 36, fond)
        self.texte(x+w/2, y+24, mot, c)

    def svg(self, titre, description):
        return ("\n".join([
            '<svg xmlns="http://www.w3.org/2000/svg" xml:lang="fr" width="440" height="196" '
            'viewBox="0 0 440 196" role="img" aria-labelledby="titre explication">',
            f'<title id="titre">{escape(titre)}</title>',
            f'<desc id="explication">{escape(description)}</desc>',
            '<rect width="440" height="196" fill="white"/>',
            '<g font-family="Arial, Helvetica, sans-serif">',
            *self.objets, "</g>", "</svg>", "",
        ])).encode("utf-8")


def planches():
    # Le dernier indice est celui du bloc après lequel insérer le dessin.
    resultats = []

    def ajouter(dessin, nom, volume, page, apres, question, lecture, limite):
        fichier = nom + "_fr.svg"
        guide = dict(question=question, raisonnement=lecture, prolongement=limite)
        resultats.append((volume, page, apres, fichier, guide, dessin.svg(question, lecture)))

    d = Dessin()
    d.etiquette(10, 28, 126, "Expliquer")
    d.etiquette(159, 28, 120, "Écouter")
    d.etiquette(302, 28, 130, "Reformuler")
    d.fleche(138, 46, 155, 46)
    d.fleche(281, 46, 298, 46)
    d.courbe("M367 66 V140 Q367 158 349 158 H91 Q73 158 73 140 V93", BLEU)
    d.fleche(73, 100, 73, 73, BLEU)
    d.texte(220, 100, "Où est l’obstacle ?", BRIQUE, 20)
    d.texte(220, 132, "Essayer un exemple", BLEU)
    ajouter(d, "apprendre_en_expliquant", "parcours", 11, 0,
            "Que nous apprend une hésitation de l’élève ?",
            "La boucle revient à l’explication après l’écoute. Une hésitation aide à choisir l’exemple suivant.",
            "Invitez l’élève à résoudre un cas nouveau pour voir ce qu’il a compris.")

    d = Dessin()
    d.cadre(16, 36, 74, 106, ENCRE, 11)
    d.cadre(22, 43, 62, 84, EAU, 5)
    d.point(53, 134, BLANC, 2)
    d.cadre(266, 28, 159, 111, ENCRE)
    d.cadre(272, 34, 147, 99, EAU, 3)
    d.trait(345, 139, 345, 149, ENCRE, 5)
    d.trait(318, 150, 372, 150, ENCRE, 5)
    for x, y, a in [(30, 66, 1), (300, 41, 2)]:
        d.courbe(f"M{x} {y+30*a} l{16*a} -{20*a} l{11*a} {12*a} l{7*a} -{6*a} l{9*a} {14*a}", VERT, 3*a)
        d.point(x+33*a, y+5*a, BRIQUE, 3*a)
    d.texte(178, 61, "Une photo", BLEU)
    d.fleche(105, 83, 250, 83, BLEU)
    d.texte(178, 112, "Réseau local", GRIS, 17)
    d.texte(54, 180, "Source")
    d.texte(345, 180, "Écran")
    ajouter(d, "photo_partage_reseau_domestique", "parcours", 27, 0,
            "Comment deux appareils partagent-ils une photo ?",
            "L’image passe du téléphone à l’écran par le réseau domestique. Un accord entre appareils doit permettre de trouver et de lire le fichier.",
            "Deux appareils reliés au même réseau peuvent encore utiliser des formats incompatibles.")

    d = Dessin()
    d.texte(220, 24, "Troisième paquet · temps en ms")
    for x, t in [(49, 0), (209, 40), (289, 60), (409, 90)]:
        d.trait(x, 58, x, 163, "#bdccd6", 1.5, True)
        d.texte(x, 49, t, GRIS, 16)
    for i, (depart, c, nom) in enumerate([(60, VERT, "A"), (40, BRIQUE, "B")]):
        y = 81 + i*57
        d.texte(22, y+6, nom, c)
        d.trait(49, y, 409, y, "#acc2d1", 2)
        x = 49+4*depart
        d.point(x, y, c, 5)
        d.fleche(x, y, 409, y, c)
        d.texte((x+409)/2, y-9, f"{90-depart} ms", c)
        d.texte(x-15, y+6, "Départ", c, 17, "end")
    d.texte(409, 185, "Même arrivée", BLEU, 18, "end")
    ajouter(d, "paquets_arrivee_commune_delais", "idees", 9, 4,
            "Deux paquets arrivés ensemble ont-ils eu le même délai ?",
            "Le troisième paquet arrive à 90 ms dans les deux cas. Parti à 60 ms dans A, il a passé 30 ms en route. Parti à 40 ms dans B, il a mis 50 ms.",
            "L’heure d’arrivée seule laisse le délai inconnu.")

    d = Dessin()
    for i, (m, n) in enumerate([("Accès accepté", "Terminal reconnu"), ("Adresse reçue", "Session ouverte"), ("Serveur joint", "Échange réussi"), ("Annonce à temps", "Besoin satisfait")]):
        y = 8+i*47
        if i < 3:
            d.trait(24, y+18, 24, y+65, GRIS, 2, True)
        c = VERT if i<3 else BLEU
        d.point(24, y+18, c, 12)
        d.texte(24, y+24, i+1, BLANC, 16)
        d.texte(46, y+24, m, c, 17, "start")
        d.fleche(199, y+18, 222, y+18, c)
        d.etiquette(233, y, 201, n, c, EAU if i<3 else CLAIR)
    ajouter(d, "acces_et_service_quatre_preuves", "idees", 17, 7,
            "Quelle observation prouve que le service a été rendu ?",
            "Chaque ligne associe un test et sa portée. Seule la dernière constate que l’annonce attendue est arrivée à temps.",
            "Le serveur de test peut répondre alors que l’application reste muette.")

    d = Dessin()
    d.texte(32, 32, "9 h", VERT, 21, "start")
    d.texte(408, 32, "9 h 20", VERT, 21, "end")
    d.texte(220, 65, "20 min en mémoire", BLEU)
    d.trait(61, 93, 377, 93, BLEU, 4, True)
    d.fleche(61, 145, 61, 94)
    d.fleche(377, 94, 377, 145)
    for x in (61,377):
        d.cadre(x-21, 73, 42, 31, CLAIR, 4)
        d.courbe(f"M{x-20} 75 l20 16 l20 -16", BLEU)
        d.trait(x-21, 104, x+21, 104, BLEU)
    d.texte(220, 122, "Trajet du drone", GRIS)
    d.etiquette(5, 151, 112, "Capteur")
    d.etiquette(321, 151, 112, "Base")
    ajouter(d, "drone_transport_message_differe", "reseaux", 121, 12,
            "Comment communiquer sans liaison continue ?",
            "Le drone reçoit le message à 9 h et le livre à 9 h 20. Sa mémoire relie deux contacts séparés dans le temps.",
            "Si le message expire après dix minutes, le trajet reste possible mais le service arrive trop tard.")

    d = Dessin()
    d.cadre(12, 14, 416, 72, CLAIR)
    d.cadre(12, 107, 416, 72, EAU)
    for y in [50,143]:
        d.point(36, y, ENCRE, 9)
        d.point(403, y, ENCRE, 9)
        for offset, c in [(-18, VERT), (18, BLEU)]:
            d.courbe(f"M46 {y} L92 {y+offset} H347 L393 {y}", c, 4)
    d.cadre(152, 21, 135, 58, SABLE)
    for y,c in [(32, VERT), (68, BLEU)]:
        d.trait(152, y, 287, y, c, 4)
    d.texte(219, 56, "Un conduit", BRIQUE, 17)
    d.courbe("M310 22 L331 78 M331 22 L310 78", BRIQUE, 5)
    d.courbe("M310 114 L331 136 M331 114 L310 136", BRIQUE, 5)
    d.texte(219, 149, "Deux conduits", VERT, 17)
    ajouter(d, "deux_liens_panne_commune", "reseaux", 189, 7,
            "Une coupure peut-elle interrompre deux liens ?",
            "En haut, les deux liens traversent un seul conduit. En bas, couper un conduit laisse le second chemin disponible.",
            "Les équipements aux extrémités restent communs aux deux chemins.")

    d = Dessin()
    d.texte(18, 25, "Capacité du lien", ENCRE, 18, "start")
    d.texte(367, 25, "10 Mbit/s", ENCRE, 18, "end")
    for i in range(10):
        d.cadre(18+35*i, 37, 32, 31, GRIS if i<7 else EAU, 4)
    d.texte(138, 91, "7 déjà utilisés", GRIS)
    d.texte(314, 91, "3 libres", VERT)
    for i in range(4):
        d.cadre(263+35*i, 110, 32, 31, BLEU if i<2 else BRIQUE, 4)
    d.trait(366, 33, 366, 153, ENCRE, 2, True)
    d.texte(246, 131, "Deux demandes de 2", ENCRE, 17, "end")
    d.texte(296, 165, "A", BLEU)
    d.texte(392, 165, "B", BRIQUE)
    d.texte(18, 185, "Il manque 1 Mbit/s", BRIQUE, 19, "start")
    ajouter(d, "deux_flux_meme_capacite", "reseaux", 478, 0,
            "Peut-on admettre les deux flux en même temps ?",
            "Chaque case représente 1 Mbit/s. Trois cases sont libres. Les deux demandes en prennent quatre, dont une au-delà de la capacité.",
            "Chacune passerait seule. L’admission doit tenir compte de la ressource partagée.")

    d = Dessin()
    d.texte(220, 23, "Règle testée · toujours « normal »")
    for x, n, total, c, titre in [(16, 99, 100, VERT, "Exactitude"), (240, 0, 10, BRIQUE, "Rappel")]:
        d.texte(x+90, 56, titre, c, 19)
        d.cadre(x, 70, 180, 34, CLAIR, 0)
        if n:
            d.cadre(x, 70, 180*n/total, 34, c, 0)
        else:
            d.trait(x, 70, x, 104, c, 4)
        d.texte(x+90, 137, f"{100*n//total} %", c, 26)
    d.texte(106, 170, "990 sur 1 000", GRIS)
    d.texte(330, 170, "0 incident sur 10", GRIS)
    ajouter(d, "classe_rare_zero_incident_detecte", "ia", 12, 1,
            "Que vaut un score de 99 % pour détecter les incidents ?",
            "Les deux barres vont de 0 à 100 %. Sur mille fenêtres, 990 sont bien classées. Les dix incidents échappent au modèle.",
            "Un détecteur peut réussir sur la majorité et rater tous les événements recherchés.")

    d = Dessin()
    d.texte(219, 24, "Une même erreur de 2 unités")
    for j, (n, v) in enumerate([(20, 10), (2, 100)]):
        y = 44+76*j
        d.texte(84, y+20, f"Sur {n}", ENCRE, 18, "end")
        for i in range(n):
            d.cadre(99+12*i, y, 10, 26, BRIQUE if i<2 else "#cad9e2", 2)
        d.texte(429, y+20, f"{v} %", BRIQUE, 20, "end")
        d.texte(99, y+48, f"2 ÷ {n}", GRIS, 16, "start")
    ajouter(d, "erreur_absolue_et_relative", "ia", 103, 0,
            "Pourquoi la même erreur pèse-t-elle dix fois plus ?",
            "Les deux cases foncées représentent la même erreur. Elles occupent 2 cases sur 20, soit 10 %, puis 2 sur 2, soit 100 %.",
            "Si la référence vaut zéro, le pourcentage d’erreur est indéfini.")

    d = Dessin()
    d.texte(220, 24, "Autour du point (1, 1)")
    d.trait(45, 154, 394, 154, GRIS, 1.5)
    d.trait(45, 154, 45, 40, GRIS, 1.5)
    # Repère local : même longueur pour une unité sur les deux axes.
    d.trait(55, 144, 255, 44, VERT, 3)
    d.point(75, 134, VERT, 5)
    d.point(235, 54, VERT, 5)
    d.trait(75, 134, 235, 134, BLEU)
    d.trait(235, 134, 235, 54, BRIQUE)
    d.texte(155, 124, "+ 2h", BLEU, 18)
    d.texte(249, 101, "+ h", BRIQUE, 18, "start")
    d.texte(103, 65, "Tangente", VERT, 18)
    d.etiquette(301, 72, 128, "Pente 1/2")
    d.texte(220, 184, "h > 0 · sur la tangente", GRIS, 16)
    ajouter(d, "tangente_et_demi_pente", "ensi", 11, 1,
            "Comment lire une dérivée égale à un demi ?",
            "Sur la tangente en (1, 1), avancer de 2h fait monter de h. Le rapport des deux accroissements vaut 1/2.",
            "Sur la courbe, cette pente est la limite des pentes des sécantes quand le pas tend vers zéro.")

    d = Dessin()
    d.texte(220, 23, "Tangente en 1 · pente 1")
    d.trait(33, 161, 213, 161, GRIS, 1.5)
    d.trait(33, 161, 33, 36, GRIS, 1.5)
    # Intégration par les milieux de (x-1)/ln(x), avec échelles égales.
    pas, somme = .001, 0
    points = ["M33 161"]
    for i in range(1400):
        x = (i+.5)*pas
        somme += pas*(x-1)/log(x)
        if i%10 == 9:
            points.append(f"L{33+88*(i+1)*pas:.2f} {161-88*somme:.2f}")
    d.courbe(" ".join(points))
    d.trait(33+88*(1-log(2)), 161, 33+88*1.6, 161-88*(log(2)+.6), BRIQUE, 2, True)
    d.point(121, round(161-88*log(2), 2), ENCRE, 4)
    d.texte(18, 180, "0", GRIS, 16)
    d.texte(121, 183, "1", GRIS, 16)
    d.texte(310, 78, "F(1) = ln 2", VERT, 20)
    d.texte(310, 116, "F′(1) = 1", BRIQUE, 20)
    d.texte(310, 151, "Hauteur ≠ pente", ENCRE, 17)
    ajouter(d, "hauteur_et_pente_en_un", "ensi", 15, 6,
            "Que lit-on au point d’abscisse 1 ?",
            "L’ordonnée de la courbe vaut ln 2. La tangente en pointillé monte d’une unité quand on avance d’une unité.",
            "L’intégration numérique guide le tracé. Les valeurs exactes viennent du calcul de F et de sa dérivée.")

    d = Dessin()
    d.texte(17, 26, "●  10 ms", VERT, 19, "start")
    d.texte(147, 26, "■  50 ms", BRIQUE, 19, "start")
    d.texte(425, 26, "Moyenne", GRIS, 17, "end")
    for j, k in enumerate([1, 4]):
        y=64+j*75
        d.texte(13, y, "Collecte" if not j else "Trafic", ENCRE, 17, "start")
        d.texte(13, y+21, f"{10*k} %", BRIQUE, 17, "start")
        for i in range(10):
            x=106+i*23
            if i<k:
                d.cadre(x-8, y-4, 17, 17, BRIQUE, 1)
            else:
                d.point(x, y+4, VERT, 7)
        d.texte(425, y+11, f"{10+4*k} ms", BLEU, 21, "end")
    d.texte(220, 187, "Une forme par requête", GRIS, 16)
    ajouter(d, "dix_requetes_deux_populations", "maths", 44, 7,
            "Comment passer de 14 à 26 ms sans ralentir le réseau ?",
            "Sur dix requêtes, remplacez trois délais de 10 ms par trois de 50 ms. Le total augmente de 120 ms, soit 12 ms de plus par requête.",
            "Les deux délais types sont inchangés. La proportion de requêtes en pointe a changé.")

    d = Dessin()
    d.texte(19, 28, "Sonde en service", VERT, 18, "start")
    d.texte(421, 28, "Prévision à vérifier", BRIQUE, 18, "end")
    d.cadre(12, 48, 188, 69, EAU)
    d.cadre(200, 48, 228, 69, SABLE)
    d.trait(202, 39, 202, 125, ENCRE, 2)
    d.texte(105, 75, "Nuit", VERT, 20)
    d.texte(105, 100, "10 à 40 %", VERT, 18)
    d.texte(316, 75, "18 h", BRIQUE, 20)
    d.texte(316, 100, "80 %", BRIQUE, 18)
    d.texte(202, 145, "Arrêt à l’aube", ENCRE, 18)
    d.texte(220, 181, "Charge maximale observée × 2", BLEU, 18)
    ajouter(d, "routeur_nuit_et_pointe", "maths", 171, 8,
            "Que manque-t-il pour vérifier les 26 ms ?",
            "La sonde s’arrête à l’aube. La charge visée à 18 h atteint deux fois le maximum mesuré la nuit.",
            "Ce sont les charges absentes de l’échantillon qui imposent l’extrapolation. Une mesure nocturne à 80 % changerait la question.")

    d = Dessin()
    d.texte(220, 25, "Hauteur calculée · z = x² + y²")
    for j, (x0, nom, niveau, c) in enumerate([(83, "Disque", 1, VERT), (357, "Losange", 9, BLEU)]):
        if j: d.courbe(f"M{x0} 75 l12 12 l-12 12 l-12 -12 Z", c, 4)
        else: d.point(x0, 87, c, 10)
        d.texte(x0, 62, f"z = {niveau}", c)
        d.texte(x0, 137, nom, c)
    d.trait(100, 87, 340, 87, GRIS, 2)
    d.trait(220, 45, 220, 143, BRIQUE, 3, True)
    d.texte(152, 78, "4", GRIS)
    d.texte(288, 78, "4", GRIS)
    d.etiquette(157, 151, 126, "Seuil 5", BRIQUE, SABLE)
    ajouter(d, "svm_hauteurs_une_dimension", "maths", 176, 7,
            "Faut-il dessiner tout l’espace pour trouver le seuil horizontal ?",
            "Reportez les deux hauteurs sur un seul axe. Entre 1 et 9, le milieu 5 est à quatre unités de chaque classe.",
            "Le seuil 2 sépare aussi les deux classes. Sa plus petite marge verticale ne vaut que 1.")

    d = Dessin()
    d.texte(121, 25, "Mots en commun", VERT, 18)
    d.texte(354, 25, "Cosinus", BLEU, 18)
    for i,(p, nb, score) in enumerate([(192,2,2/6**.5),(194,2,2/6**.5),(173,1,.5),(193,0,0)]):
        y=52+39*i
        d.texte(15, y+6, f"p. {p}", ENCRE, 17, "start")
        for k in range(2):
            d.point(115+31*k, y, VERT, 7, k>=nb)
        d.cadre(193, y-9, 156, 18, CLAIR, 3)
        if score:d.cadre(193, y-9, round(156*score, 2), 18, BLEU, 3)
        d.texte(427, y+6, f"{score:.2f}".replace(".",","), BLEU, 17, "end")
    ajouter(d, "rag_classement_deux_justifications", "maths", 216, 6,
            "Pourquoi lire les deux premiers extraits ?",
            "Les pages 192 et 194 ont les deux mots recherchés et le même score de 0,82 environ. Chacune apporte un argument différent.",
            "Une bonne correspondance de mots ne suffit pas à valider un argument. Il faut relire les passages.")

    d = Dessin()
    d.texte(146, 26, "Cas connus", VERT, 18)
    d.texte(366, 26, "Cas inédit", BRIQUE, 18)
    d.cadre(319, 36, 100, 150, SABLE)
    for x, t in [(55, "000"), (154, "001"), (365, "010")]:
        d.texte(x, 63, t, ENCRE, 20)
    for y, mot, r in [(101,"Dernier bit",0),(153,"Parité",1)]:
        for x, v in [(55,0),(154,1),(365,r)]:
            d.point(x, y, VERT if x<319 else BRIQUE, 16)
            d.texte(x, y+7, v, BLANC, 20)
        d.texte(244, y+6, mot, ENCRE, 17)
    ajouter(d, "deux_regles_un_cas_inedit", "maths", 232, 7,
            "Deux règles qui réussissent les mêmes exemples sont-elles équivalentes ?",
            "Sur 000 et 001, le dernier bit et la parité donnent les mêmes réponses. Sur 010, la première règle donne 0 et la seconde donne 1.",
            "Choisir l’une avant d’observer 010 demande une hypothèse supplémentaire. C’est le rôle du biais inductif.")

    return resultats
