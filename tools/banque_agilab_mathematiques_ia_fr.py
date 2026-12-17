"""Construire la banque externe de Learning & Assessment à partir du guide publié."""

import csv
import hashlib
import json
from pathlib import Path

if __package__:
    from . import architecture_guide_ia_fr as arch
else:
    import architecture_guide_ia_fr as arch

BOOKS = Path(__file__).resolve().parents[1] / "livres"
BANK = BOOKS / "parcours_agilab_mathematiques_ia_fr.json"
TABLE = BOOKS / "exercices_agilab_mathematiques_ia_fr.csv"
PDF = "Lire_les_mathematiques_de_l_IA_Notations_et_premiers_articles_fr.pdf"
URL = "https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/"
EXTRA = {
    "pertes": (
        "Pourquoi le modèle normal conduit-il aux carrés et que change une sonde deux fois moins précise, d’écart-type doublé ?",
        "Sous indépendance, le logarithme négatif additionne des carrés divisés par deux fois la variance et des constantes. Doubler l’écart-type divise le poids par quatre.",
        ["Énoncer les hypothèses", "Transformer le produit", "Calculer le poids"],
    ),
    "bases": (
        "Une matrice est inversible. Une petite erreur de lecture peut-elle avoir une grande conséquence ?",
        "La diagonale 1 et 0,01 permet une inversion unique. Une erreur de 0,01 sur la seconde lecture devient 1 sur la solution. Le rang et le conditionnement répondent à deux questions différentes.",
        ["Établir l’unicité", "Calculer un écart", "Distinguer les notions"],
    ),
    "derivees": (
        "Pourquoi tester la rétropropagation sur une matrice carrée symétrique peut-il être trompeur ?",
        "Une matrice symétrique égale sa transposée. Avec une sortie à trois composantes et deux entrées, seule la transposée ramène trois erreurs à deux dérivées. Vérifier par des différences centrées.",
        ["Identifier la symétrie", "Changer les dimensions", "Contrôler le gradient"],
    ),
    "dualite": (
        "Comment prouver qu’un point réalisable minimise un coût sans comparer tous les points ?",
        "Le minimum du lagrangien à multiplicateurs fixés est une borne inférieure si les signes sont adaptés. Un point réalisable qui atteint la borne est optimal. Une borne stricte seule ne le certifie pas.",
        ["Justifier la borne", "Vérifier les contraintes", "Établir l’égalité"],
    ),
    "information": (
        "Un filtre écarte les variables sans information individuelle sur la cible. Que peut-il perdre ?",
        "Deux bits indépendants équilibrés ont chacun une information nulle sur leur ou exclusif. Ensemble ils déterminent la cible et apportent un bit. Le filtre supprime cette interaction.",
        [
            "Décrire les quatre cas",
            "Comparer les entropies",
            "Identifier l’interaction",
        ],
    ),
    "risque": (
        "Après vingt essais, l’équipe retient le modèle sans faute en test. Comment examiner cette conclusion ?",
        "Le choix a utilisé le test. Pour une liste fixée à l’avance, une borne par réunion tient compte des vingt essais. Pour évaluer le choix final, réserver des observations neuves de la population visée.",
        [
            "Distinguer choix et mesure",
            "Tenir compte des essais",
            "Prévoir un contrôle indépendant",
        ],
    ),
    "rag": (
        "La page 173 citée par un générateur prouve-t-elle que les erreurs doivent suivre une loi normale ?",
        "La page 173 évalue une droite sur d’autres observations. La page 192 fait de la normalité une hypothèse pour justifier une perte. Il faudrait étudier les résidus et le protocole de mesure pour en juger.",
        [
            "Ouvrir la citation",
            "Identifier l’hypothèse",
            "Indiquer la preuve manquante",
        ],
    ),
    "fidelite": (
        "Pourquoi la fidélité à l’arrivée ne mesure-t-elle pas la fidélité à toutes les étapes ?",
        "Une consigne déformée peut être réparée. Ce chemin ajoute des succès à l’arrivée sans avoir préservé la consigne à chaque étape.",
        [
            "Distinguer les deux événements",
            "Compter les corrections",
            "Énoncer les hypothèses",
        ],
    ),
    "centres": (
        "Deux centres se stabilisent. Avez-vous trouvé le minimum global ?",
        "Les deux départs du guide sont stables à des coûts différents. Pour ces délais triés, les cinq coupures permettent de certifier le coût 26,5.",
        [
            "Donner un contre-exemple",
            "Comparer les coûts",
            "Justifier la recherche exhaustive",
        ],
    ),
    "acp": (
        "Pourquoi un axe qui conserve presque toute la variance peut-il manquer une panne ?",
        "Une hausse compensée par une baisse égale est orthogonale à l’axe commun. Sa projection est nulle. Conserver une différence entre capteurs permet de la suivre.",
        ["Identifier l’axe", "Calculer le contraste", "Proposer une autre mesure"],
    ),
    "tournoi": (
        "Le finaliste battu est-il toujours le deuxième passage ?",
        "D perd directement contre B et devance H, le finaliste. Tout deuxième doit perdre face au minimum. Comparer les seuls adversaires directs suffit.",
        [
            "Nommer le contre-exemple",
            "Établir la propriété",
            "Écarter le coût des distances",
        ],
    ),
    "ridge": (
        "Pourquoi fixer la variance de chaque nouvelle colonne ne reproduit-il pas la pénalisation souhaitée ?",
        "À variance fixe positive, la somme des carrés croît. Pour garder une pénalité limite finie, on divise la variance par le nombre de colonnes indépendantes.",
        [
            "Préciser la normalisation",
            "Relier la somme à la pénalité",
            "Distinguer limite et prévision",
        ],
    ),
    "copies": (
        "Deux coefficients de lasso valent 1 et 0 pour deux copies identiques. Que révèle le zéro ?",
        "La somme seule intervient. Toute répartition positive ou nulle de somme 1 donne la même prévision. On ne peut pas attribuer une importance unique aux deux copies.",
        ["Identifier la somme", "Exhiber deux solutions", "Limiter l’interprétation"],
    ),
    "garantie": (
        "Peut-on entraîner les six règles sur le même lot et conserver le facteur un sur 64 ?",
        "La garantie utilise l’indépendance des échecs. Si les échecs coïncident, leur probabilité commune peut rester égale à un demi. Un lot de validation partagé et indépendant reste possible.",
        [
            "Justifier le produit",
            "Donner un cas limite",
            "Distinguer entraînement et validation",
        ],
    ),
    "gaussien": (
        "Faut-il ajouter la variance du bruit à celle du signal après observation ?",
        "Pour le signal seul, sa variance conditionnelle suffit. Pour une nouvelle lecture avec un bruit indépendant de variance 0,25, il faut ajouter 0,25.",
        ["Nommer la cible", "Préciser l’indépendance", "Additionner les variances"],
    ),
    "debruitage": (
        "Pourquoi le meilleur débruitage selon les carrés peut-il donner le mauvais chiffre ?",
        "Une seule barre peut franchir le seuil malgré une erreur moyenne faible. Avec le seuil de 0,50, A transforme un 8 en 0. Mesurer aussi le coût de lecture.",
        ["Comparer les carrés", "Lire le seuil", "Choisir les critères"],
    ),
    "lots": (
        "Quand faut-il pondérer les gradients moyens par les effectifs ?",
        "Pour donner le même poids à chaque observation, recomposer les sommes à paramètre commun puis diviser par l’effectif total. À effectifs égaux, la moyenne simple suffit.",
        ["Définir l’objectif", "Pondérer les lots", "Identifier le cas égal"],
    ),
    "groupes": (
        "Pourquoi choisir les variables avant de constituer les lots peut-il créer une fuite ?",
        "Le choix peut dépendre des étiquettes censées rester cachées. Une colonne parmi les 256 peut coder toutes les réponses. Refaire la sélection dans chaque lot d’apprentissage.",
        [
            "Repérer les étiquettes exposées",
            "Expliquer le score trompeur",
            "Corriger la procédure",
        ],
    ),
    "sondage": (
        "Pourquoi choisir dix mesures par strate si la pointe ne compte que pour un cinquième ?",
        "La dispersion de pointe est quatre fois plus grande. Les produits des poids par les écarts-types sont égaux. Les deux tailles optimales sont donc égales à coût identique.",
        [
            "Distinguer poids et taille",
            "Utiliser la dispersion",
            "Préciser les hypothèses",
        ],
    ),
    "pivot": (
        "Quel invariant autorise la suppression de tout un groupe autour du pivot ?",
        "Le groupe restant contient l’élément demandé au rang mis à jour. Si on part à droite, retrancher le nombre de valeurs plus petites et le pivot. La taille décroît.",
        ["Identifier le groupe", "Mettre le rang à jour", "Justifier la fin"],
    ),
    "alertes": (
        "Pourquoi une excellente détection des événements rares peut-elle laisser beaucoup de fausses alertes ?",
        "Les courbes ordinaires sont beaucoup plus nombreuses. Leur faible taux d’alerte produit ici près de mille faux positifs pour 90 vrais. Il faut mesurer la précision en plus du rappel.",
        [
            "Utiliser les effectifs",
            "Distinguer rappel et précision",
            "Préciser la fréquence de base",
        ],
    ),
    "animer": (
        "Que prouve une série de douze lancers où 8 apparaît plus souvent que 7 ?",
        "Elle montre une fluctuation possible. Les 36 couples équiprobables donnent six façons d’obtenir 7 contre cinq pour 8. Une simulation finie ne remplace pas ce dénombrement.",
        [
            "Distinguer fréquence et probabilité",
            "Compter les couples",
            "Préciser le rôle de l’indépendance",
        ],
    ),
    "actif": (
        "Pourquoi 101 ne fournit-il aucune information après 010 ?",
        "Les mots sont complémentaires. La règle impose deux réponses opposées. Demander 011 départage les deux lignes restantes.",
        [
            "Nommer la contrainte",
            "Identifier les règles restantes",
            "Choisir une question utile",
        ],
    ),
    "classe": (
        "Sur trente essais on ne voit aucun signal. Que peut-on affirmer ?",
        "Le taux observé est nul. Un taux réel positif reste compatible. Avec une probabilité de 24 sur 4096 et trente essais indépendants, zéro signal survient dans environ 84 % des expériences.",
        ["Nommer le taux observé", "Donner le modèle", "Calculer la probabilité"],
    ),
    "abstention": (
        "Peut-on comparer deux services par le seul taux d’erreur parmi les réponses envoyées ?",
        "La couverture peut être différente. Une abstention générale laisse ce taux indéfini. Inclure le coût et la qualité de vérification.",
        ["Définir la couverture", "Examiner le dénominateur nul", "Comparer les coûts"],
    ),
    "reparer": (
        "Une dérivée nulle en zéro prouve-t-elle un minimum ?",
        "La fonction opposée au carré a un maximum en zéro. Sous convexité et dérivabilité sur la droite, la tangente horizontale borne la fonction par en dessous.",
        [
            "Énoncer l’implication",
            "Réfuter la réciproque",
            "Rétablir une condition suffisante",
        ],
    ),
    "perplexite": (
        "Pourquoi conserver le même texte quand on change de découpage en jetons ?",
        "Le coût par jeton dépend du découpage. Pour comparer à longueur commune, sommer les bits sur le même texte puis diviser par ses octets en conservant encodage et contexte.",
        ["Distinguer les unités", "Fixer le corpus", "Justifier la normalisation"],
    ),
    "transport": (
        "Deux distributions de même moyenne ont-elles une distance de Wasserstein nulle ?",
        "Une masse à 25 et deux demi-masses à 10 et 40 ont la même moyenne et une distance de 15 pour le coût absolu.",
        ["Construire deux lois", "Comparer leurs moyennes", "Calculer le coût"],
    ),
    "atlas": (
        "Comment tester une justification qui multiplie deux probabilités ?",
        "Identifier les événements et la population. Vérifier l’indépendance ou calculer le taux conditionnel. Deux copies du même contrôle montrent le risque.",
        ["Nommer la population", "Identifier le produit", "Proposer un cas contraire"],
    ),
    "hasard": (
        "Si le taux de fausses alertes parmi les tirages est de 0,586 %, connaît-on la part des suites inventées parmi les alertes ?",
        "Il manque la proportion de suites inventées et la fréquence du signal pour ces suites. Si toutes les suites viennent de la pièce, toutes les alertes sont fausses.",
        [
            "Distinguer les deux conditions",
            "Donner les informations manquantes",
            "Construire un exemple limite",
        ],
    ),
    "relais": (
        "La moyenne reste fixe à chaque tour. Pourquoi cela ne garantit-il pas que les relais vont tous afficher cette moyenne ?",
        "Avec quatre relais, les listes (0, 4, 0, 4) et (4, 0, 4, 0) alternent. La moyenne vaut toujours 2, mais chaque relais oscille et l’écart reste égal à 4.",
        [
            "Donner un état initial",
            "Calculer les deux tours",
            "Conclure sur les écarts",
        ],
    ),
    "afficheur": (
        "Le modèle reçoit le même couple pour 2, 3 et 5. Peut-on garantir de les distinguer avec un seul bit de plus ? Justifiez votre réponse.",
        "Les trois chiffres partagent le couple (3, 2). Un bit offre deux valeurs seulement, donc au moins deux chiffres resteront confondus.",
        [
            "Identifier les chiffres confondus",
            "Compter les messages possibles",
            "Expliquer la limite",
        ],
    ),
    "olympiades": (
        "Comment deux détecteurs peuvent-ils échanger leur rang quand le jury change de moyenne ?",
        "Pour les couples (0,9 et 0,1) et (0,4 et 0,4), les moyennes arithmétiques sont 0,5 et 0,4. Les scores F1 sont 0,18 et 0,4. La moyenne harmonique pénalise le déséquilibre. Examiner le coût des omissions.",
        [
            "Construire les couples",
            "Montrer le renversement",
            "Relier au choix du critère",
        ],
    ),
    "flux": (
        "Un détecteur classe bien 99 % des flux et manque le seul gros flux. Expliquez le score puis proposez une épreuve pour de nouvelles communications.",
        "Compter les flux donne très peu de poids au gros flux. Le rappel sur ce groupe est nul. Mesurer aussi la part de paquets manqués, séparer les identifiants entre lots et réserver une période ultérieure.",
        ["Définir l’unité", "Calculer le rappel", "Éviter une fuite entre les lots"],
    ),
    "fusion": (
        "Deux sondes ont le même écart-type. Dans quel cas leur moyenne divise-t-elle la variance par deux ? Que se passe-t-il si la seconde recopie la première ?",
        "Pour deux erreurs indépendantes de même variance, la variance de la somme double et la division par deux des mesures divise cette variance par quatre. Une copie est parfaitement corrélée avec l’original si la variance est positive. Leur moyenne conserve la variance initiale.",
        [
            "Préciser l’hypothèse",
            "Justifier le facteur deux",
            "Traiter le cas de la copie",
        ],
    ),
    "hyperloglog": (
        "Deux sites partagent une partie de leurs flux. Comment fusionner leurs registres HyperLogLog et quelle garantie obtient-on ?",
        "Aligner les identifiants, le hachage et la taille des registres, puis prendre le maximum case par case. On retrouve les registres d’un traitement commun. La cardinalité reste estimée et son erreur type ne borne pas chaque essai.",
        [
            "Aligner les paramètres",
            "Justifier le maximum",
            "Distinguer registres et estimation",
        ],
    ),
    "regression": (
        "Une droite ajuste exactement toutes les mesures de nuit. Pourquoi peut-elle se tromper en pointe et comment contrôler une mesure extrême ?",
        "La plage de charge observée exclut la pointe. Vérifier l’unité, l’horodatage et les retransmissions avant de corriger un relevé. Réserver une journée couvrant chaque régime et comparer les erreurs sur les mêmes fenêtres.",
        [
            "Décrire la population cible",
            "Contrôler la mesure",
            "Proposer un test indépendant",
        ],
    ),
    "svm": (
        "Pour les deux anneaux, expliquez comment un plan donne un cercle puis ce que le noyau évite de calculer.",
        "On ajoute z = x² + y². Le plan médian z = 5 redonne le cercle x² + y² = 5. Le noyau calcule le produit scalaire des images à partir des entrées, sans construire explicitement ces images.",
        [
            "Justifier la nouvelle coordonnée",
            "Retrouver le cercle",
            "Expliquer le produit scalaire implicite",
        ],
    ),
    "attention": (
        "Trois requêtes de dimension 2 rencontrent cinq clés de dimension 2 et cinq valeurs de dimension 4. Donnez les dimensions des scores et des sorties, puis expliquez la normalisation.",
        "Les scores sont de taille 3 × 5. Chaque ligne donne cinq poids de somme 1. Le produit par les valeurs 5 × 4 donne une sortie 3 × 4.",
        ["Justifier les deux produits", "Nommer l’axe de normalisation"],
    ),
    "geometrie": (
        "Deux populations ont la même matrice de corrélation. Peut-on en déduire le même risque optimal de Bayes ?",
        "Les moments du second ordre ne fixent généralement pas les lois conditionnelles. Le chevauchement des classes peut changer. Un score empirique ne suffit pas à identifier le risque optimal.",
        [
            "Distinguer corrélation et loi conditionnelle",
            "Relier le chevauchement au risque",
            "Séparer score observé et optimum",
        ],
    ),
    "bayes": (
        "Pourquoi une règle commettant 78 erreurs peut-elle être préférable à celle qui en commet 58 à la page 167 ?",
        "Le coût pondéré passe de 232 à 132 points pour mille minutes. Une omission coûte quatre fois plus qu’une fausse alerte.",
        ["Calculer les deux coûts", "Nommer la perte minimisée"],
    ),
    "temps": (
        "Une équipe mélange les mois, normalise la série complète puis choisit son seuil sur le test. Expliquez comment réviser le protocole.",
        "Séparer chronologiquement, ajuster la normalisation sur le seul passé de chaque découpage, choisir le seuil sur validation et réserver un nouveau test intact.",
        [
            "Respecter la chronologie",
            "Réajuster chaque transformation",
            "Protéger le test",
        ],
    ),
    "neurone": (
        "Pourquoi une frontière affine unique ne sépare-t-elle pas les quatre entrées binaires du XOR regroupées selon l’accord ou le désaccord ?",
        "Les deux diagonales relient les points de même classe et se croisent. Une fonction affine ne peut placer leur milieu commun strictement de deux côtés opposés.",
        ["Identifier les deux classes", "Justifier par le milieu commun"],
    ),
    "bilan": (
        "Défendez la décision de la page 161 et précisez quelle observation la ferait changer.",
        "Une réponse argumentée indique le critère, la décision, les mesures qui la soutiennent et une condition de révision. Confronter les cinq productions aux pages 157 à 162.",
        ["Critère et unité", "Décision justifiée", "Contre-exemple"],
    ),
    "calibration": (
        "Dans la figure 1 de Guo et ses coauteurs, distinguez le meilleur taux de réussite et la meilleure calibration. Quelle information manque dans les panneaux inférieurs ?",
        "ResNet classe mieux, LeNet est mieux calibré sur cet exemple. La pondération exige les effectifs par intervalle. Voir la page 170.",
        ["Interpréter les deux réseaux", "Expliquer le rôle des effectifs"],
    ),
    "mauna": (
        "Avant de révéler 2021, justifiez votre choix entre A, B et C sur 2019 et 2020. Indiquez une faiblesse du protocole.",
        "B minimise l’erreur absolue moyenne de validation, environ 0,484 ppm. La reconstruction rétrospective ignore notamment les délais de publication. Conserver la décision avant le test.",
        ["Citer la référence", "Reproduire le classement", "Discuter la portée"],
    ),
}
PREREQUIS = {
    "pertes": ["regression", "densite"],
    "bases": ["valeurs", "regularisation"],
    "derivees": ["gradient", "bases"],
    "dualite": ["fusion", "svm", "derivees"],
    "information": ["bayes", "pertes"],
    "risque": ["information", "calibration"],
    "rag": ["audit", "norme"],
    "olympiades": ["risque", "rag"],
    "fidelite": ["condition", "bayes"],
    "centres": ["objectif", "pertes"],
    "acp": ["valeurs", "bases"],
    "tournoi": ["rag"],
    "ridge": ["bases", "risque"],
    "copies": ["ridge"],
    "garantie": ["risque"],
    "gaussien": ["svm", "fusion"],
    "debruitage": ["afficheur", "pertes"],
    "lots": ["gradient"],
    "groupes": ["regression", "risque"],
    "sondage": ["condition", "regression"],
    "pivot": ["tournoi"],
    "alertes": ["bayes", "calibration"],
    "animer": ["centres", "acp", "sondage"],
    "hasard": ["animer", "groupes"],
    "actif": ["olympiades"],
    "classe": ["hasard"],
    "abstention": ["rag", "risque"],
    "reparer": ["actif"],
    "perplexite": ["rag"],
    "transport": ["perplexite"],
    "atlas": ["reparer"],
    "relais": ["valeurs", "neurone"],
    "afficheur": ["bayes", "information"],
    "flux": ["condition", "regression", "bayes"],
    "fusion": ["objectif", "incertitude", "pearson"],
    "hyperloglog": ["flux", "simulation"],
    "regression": ["manquants", "simulation", "objectif"],
    "svm": ["norme", "geometrie"],
    "masque": ["attention"],
    "decode": ["masque"],
    "memoire": ["decode", "cache"],
    "inference": ["memoire"],
    "gradient": ["norme"],
    "densite": ["condition"],
    "valeurs": ["norme"],
    "objectif": ["gradient"],
    "attention": ["gradient", "neurone"],
    "synthese": ["objectif"],
    "geometrie": ["valeurs", "bayes", "neurone"],
    "bayes": ["condition"],
    "manquants": ["condition"],
    "simulation": ["condition"],
    "pearson": ["valeurs"],
    "incertitude": ["simulation"],
    "temps": ["manquants"],
    "neurone": ["objectif", "norme"],
    "raisonner": ["condition"],
    "audit": ["debit"],
    "cache": ["debit"],
    "bilan": ["neurone", "audit"],
    "calibration": ["condition"],
    "regularisation": ["objectif"],
    "mauna": ["temps", "regularisation"],
}
SPECIAL = {
    "bilan": ["Construction", "Prévision", "Critique", "Transfert", "Décision"],
    "calibration": ["Symboles", "Calcul", "Conditions", "Figure", "Vérification"],
    "mauna": [
        "Données et contrôle des mois",
        "Découpage et référence A",
        "Calcul et validation",
        "Test et limite",
        "Lecture critique de la figure",
    ],
}


def build_bank(pdf_data, edition, resources):
    digest = hashlib.sha256(pdf_data).hexdigest()
    source = {
        "source_id": "guide",
        "title": "Lire les mathématiques de l’IA",
        "revision": edition,
        "sha256": digest,
    }
    competencies = []
    cases = []
    with TABLE.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file, delimiter="|"))
    for row in rows:
        key = row["identifiant"]
        change = row["changement"]
        numbers = []
        for section in row["pages"].split(","):
            bounds = list(map(int, section.split("-")))
            numbers.extend(range(bounds[0], bounds[-1] + 1))
        a = numbers[0]
        part = arch.PART[arch.ORDER[a - 1]]
        pages = "p. " + arch.sections(numbers)
        title = f"{part} · {pages} · {row['objectif']}"
        artifacts = [
            name
            for lo, hi, name in resources
            if any(lo <= arch.ORDER[n - 1] <= hi for n in numbers)
        ]
        if key == "calibration":
            artifacts.append("tp_autoevaluation_ia_fr.ipynb")
        if key == "olympiades":
            artifacts.append("tp_generalisation_et_validation_independante_fr.ipynb")
        if key == "geometrie":
            artifacts += ["xor_quatre_couples_fr.svg"]
        if key == "regularisation":
            artifacts += ["surapprentissage_capteur_fr.svg"]
        artifacts = list(dict.fromkeys(artifacts))
        review = {
            "regularisation": 158,
            "geometrie": 157,
            "bayes": 157,
            "mauna": 159,
            "synthese": 63,
            "calibration": 152,
        }.get(key, arch.ORDER[a - 1])
        retry = f"Relire la page {arch.PAGE[review]}. " + row["atelier"]
        ids = []

        def add(suffix, label, prompt, assessment):
            identity = key + suffix
            ids.append(identity)
            question = dict(
                schema="agilab.learning_assessment.question.v1",
                remediation=retry,
                **assessment,
            )
            case = dict(
                case_id=identity,
                title=title + label,
                student_prompt=prompt
                + f"\n\n[Télécharger le guide {edition}]({URL}{PDF}#page={a}) · {pages}",
                question_assessment=question,
            )
            if suffix == "_transfert":
                case["transfer_variant"] = dict(
                    of=key,
                    dimensions=["load", "constraint"],
                    changes="Nouvelle situation, " + change + ".",
                )
            cases.append(case)

        for variant in (False, True):
            prefix = "autre_" if variant else ""
            unit = row[prefix + "unite"]
            prompt = row["variante" if variant else "question"]
            add(
                "_transfert" if variant else "",
                " · transfert" if variant else "",
                prompt + f" Unité à saisir « {unit} ».",
                dict(
                    kind="numeric",
                    expected=float(row[prefix + "resultat"]),
                    unit=unit,
                    absolute_tolerance=0.0005,
                    relative_tolerance=0,
                    explanation=row[prefix + "explication"],
                ),
            )
        if key in EXTRA:
            prompt, ref, criteria = EXTRA[key]
            add(
                "_justifier",
                " · justification",
                prompt,
                dict(
                    kind="open_response",
                    reference_answer=ref,
                    criteria=criteria,
                    explanation=ref,
                ),
            )
        rubric = SPECIAL.get(
            key,
            [
                "Justifier la démarche",
                "Reproduire le calcul",
                "Discuter une limite ou un cas contraire",
            ],
        )
        instructions = (
            row["atelier"]
            + f" Consulter le guide {pages}. Joindre le travail et expliquer un résultat qui ferait changer la conclusion."
        )
        if key in SPECIAL:
            instructions += " Pour retrouver le barème du guide, utiliser 0, 2 ou 4 par critère pour une preuve absente, partielle ou complète. Diviser la somme par deux pour obtenir la note sur dix. Conserver le score natif sur quatre séparément."
        practical = dict(
            instructions=instructions,
            deliverables=["Rapport daté, calculs et justificatifs"],
            artifact_refs=artifacts,
            rubric=[
                dict(criterion_id=f"preuve{i}", description=desc)
                for i, desc in enumerate(rubric, 1)
            ],
        )
        competencies.append(
            dict(
                competency_id=key,
                title=title,
                outcome=row["objectif"],
                prerequisites=PREREQUIS.get(key, []),
                source_refs=[dict(source_id="guide", section=pages)],
                diagnostic_case_ids=ids,
                practical_assessment=practical,
            )
        )
    program = dict(
        schema="tescia-assessment-program.v1",
        program_id="guide_mathematiques_ia",
        title="Lire les mathématiques de l’IA",
        version=edition,
        sources=[source],
        competencies=competencies,
    )
    return (
        json.dumps(
            dict(
                schema="agilab.tescia_diagnostic.cases.v1",
                cases=cases,
                assessment_program=program,
            ),
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    ).encode()
