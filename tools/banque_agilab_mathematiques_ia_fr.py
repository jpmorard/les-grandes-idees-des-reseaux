"""Construire la banque externe de Learning & Assessment à partir du guide publié."""

import csv
import hashlib
import json
from pathlib import Path

BOOKS = Path(__file__).resolve().parents[1] / "livres"
BANK = BOOKS / "parcours_agilab_mathematiques_ia_fr.json"
TABLE = BOOKS / "exercices_agilab_mathematiques_ia_fr.csv"
PDF = "Lire_les_mathematiques_de_l_IA_Notations_et_premiers_articles_fr.pdf"
URL = "https://github.com/jpmorard/les-grandes-idees-des-reseaux/blob/main/livres/"
EXTRA = {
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
        "Pourquoi une règle commettant 78 erreurs peut-elle être préférable à celle qui en commet 58 à la page 157 ?",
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
        "Défendez la décision de la page 149 et précisez quelle observation la ferait changer.",
        "Une réponse argumentée indique le critère, la décision, les mesures qui la soutiennent et une condition de révision. Confronter les cinq productions aux pages 145 à 150.",
        ["Critère et unité", "Décision justifiée", "Contre-exemple"],
    ),
    "calibration": (
        "Dans la figure 1 de Guo et ses coauteurs, distinguez le meilleur taux de réussite et la meilleure calibration. Quelle information manque dans les panneaux inférieurs ?",
        "ResNet classe mieux, LeNet est mieux calibré sur cet exemple. La pondération exige les effectifs par intervalle. Voir la page 160.",
        ["Interpréter les deux réseaux", "Expliquer le rôle des effectifs"],
    ),
    "mauna": (
        "Avant de révéler 2021, justifiez votre choix entre A, B et C sur 2019 et 2020. Indiquez une faiblesse du protocole.",
        "B minimise l’erreur absolue moyenne de validation, environ 0,484 ppm. La reconstruction rétrospective ignore notamment les délais de publication. Conserver la décision avant le test.",
        ["Citer la référence", "Reproduire le classement", "Discuter la portée"],
    ),
}
PREREQUIS = {
    "masque": ["attention"],
    "decode": ["masque"],
    "memoire": ["decode", "cache"],
    "inference": ["memoire"],
    "gradient": ["norme"],
    "densite": ["condition"],
    "valeurs": ["norme"],
    "objectif": ["gradient"],
    "attention": ["gradient", "norme"],
    "synthese": ["objectif"],
    "geometrie": ["valeurs"],
    "bayes": ["condition"],
    "manquants": ["condition"],
    "simulation": ["condition"],
    "pearson": ["geometrie"],
    "incertitude": ["simulation"],
    "temps": ["manquants"],
    "neurone": ["attention", "geometrie"],
    "raisonner": ["condition"],
    "audit": ["debit"],
    "cache": ["debit"],
    "bilan": ["neurone", "audit"],
    "calibration": ["condition"],
    "regularisation": ["objectif"],
    "mauna": ["temps", "regularisation"],
}
# Each pair identifies the two changes presented before a transfer attempt.
CHANGES = [
    "volume et unité de temps",
    "longueurs et trajet autorisé",
    "dérivée et borne de réglage",
    "durée et période",
    "effectifs et groupe de référence",
    "plage et sens de l’inégalité",
    "matrice et sens de transformation",
    "consigne et quantité demandée",
    "entrées et branche de la fonction",
    "effectif et fonction de perte",
    "scores et objet de comparaison",
    "effectifs et coût des erreurs",
    "taille du parc et borne demandée",
    "nombre d’essais et agrégation",
    "observations et règle d’alarme",
    "effectif et borne recherchée",
    "prévisions et comparaison",
    "entrées et architecture",
    "nombre d’essais et dépendance",
    "volume et débit disponible",
    "longueur et concurrence",
    "répartition et poids des sites",
    "effectifs et regroupement",
    "pénalité et réajustement",
    "horizon et référence de comparaison",
    "longueur et préfixe en cache",
    "nombre de positions et cumul des scores",
    "partage entre lecteurs et pagination",
    "budget mémoire et concurrence",
]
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
    for row, change in zip(rows, CHANGES, strict=True):
        a, b = int(row["debut"]), int(row["fin"])
        part = next(
            label
            for end, label in [
                (29, "I"),
                (56, "II"),
                (68, "III"),
                (94, "IV"),
                (116, "V"),
                (160, "VI"),
                (180, "VII"),
            ]
            if b <= end
        )
        key = row["identifiant"]
        pages = f"p. {a} à {b}"
        title = f"{part} · {pages} · {row['objectif']}"
        artifacts = [name for lo, hi, name in resources if lo <= b and hi >= a]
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
        }.get(key, a)
        retry = f"Relire la page {review}. " + row["atelier"]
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
                + f"\n\n[Guide {edition}, {pages}]({URL}{PDF}#page={a})",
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
