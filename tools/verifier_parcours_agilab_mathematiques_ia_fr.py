"""Contrôles de compatibilité avec l’application publiée Learning & Assessment."""

import re
import sys
from importlib.util import find_spec
from pathlib import Path

import pymupdf as pdf

from banque_agilab_mathematiques_ia_fr import BANK, BOOKS, PDF

if not find_spec("learning_assessment"):
    package = find_spec("agi_app_learning_assessment")
    if not package or not package.submodule_search_locations:
        raise SystemExit(
            "Installer agi-app-learning-assessment pour tester le parcours."
        )
    sys.path.insert(
        0,
        str(
            Path(next(iter(package.submodule_search_locations)))
            / "project/learning_assessment_project/src"
        ),
    )

from agi_web.testing import AppTest
from learning_assessment.domain import assessment_session as sessions
from learning_assessment.domain.assessment_program import build_program_coverage_report
from learning_assessment.ui.program_learning import (
    read_bank_bytes,
    render_program,
    select_bank,
)


def check_content(bank):
    guide = (BOOKS / PDF).read_bytes()
    sessions.verify_sources(bank, {"guide": guide})
    try:
        sessions.verify_sources(bank, {"guide": guide + b"!"})
    except ValueError:
        pass
    else:
        raise AssertionError("Une autre édition a été acceptée")
    program = bank["assessment_program"]
    cases = bank["cases"]
    report = build_program_coverage_report(program, cases)
    assert (
        report["status"] == "curriculum_ready"
        and report["learner_mastery"] == "not_assessed"
    )
    assert report["linked_case_count"] == len(cases) == 180
    assert report["ready_competency_count"] == 67
    pages = []
    files = set()
    with pdf.open(stream=guide, filetype="pdf") as doc:
        assert program["version"] in doc[0].get_text()
        assert any(
            link.get("uri", "").endswith(BANK.name) for link in doc[2].get_links()
        )
        seen = set()
        for c in program["competencies"]:
            assert set(c["prerequisites"]) <= seen
            seen.add(c["competency_id"])
            for part in c["source_refs"][0]["section"].split(","):
                bounds = list(map(int, re.findall(r"\d+", part)))
                pages.extend(range(bounds[0], bounds[-1] + 1))
            files.update(c["practical_assessment"]["artifact_refs"])
        assert sorted(pages) == list(range(3, len(doc) + 1))
        assert files == set(doc.embfile_names())
        for name in files:
            assert doc.embfile_get(name) == (BOOKS / name).read_bytes()
    print(len(pages), "pages pédagogiques et", len(files), "ressources contrôlées")


def check_results(bank):
    import csv
    from math import hypot, isclose
    from statistics import mean

    with (BOOKS / "co2_mensuel_mauna_loa_2016_2021.csv").open() as f:
        y = [float(row["co2_ppm"]) for row in csv.DictReader(f)]

    def annual(end):
        return (mean(y[end - 12 : end]) - mean(y[:12])) / (end // 12 - 1)

    growth = annual(60)
    test = [now - past for now, past in zip(y[60:], y[48:60], strict=True)]
    gain = mean(abs(d) - abs(d - growth) for d in test)
    # Recalcul par les chemins de longueur deux, puis par les tailles des classes.
    ring = [0, 4, 0, 4, 2]
    two = [(ring[i - 2] + 2 * ring[i] + ring[(i + 2) % 5]) / 4 for i in range(5)]
    four = [0, 4, 0, 4]
    mix = [(four[i - 1] + 2 * four[i] + four[(i + 1) % 4]) / 4 for i in range(4)]

    def cout(*groupes):
        return sum((x - mean(g)) ** 2 for g in groupes for x in g)

    values = {
        "fidelite": (100 * (0.35 + 0.59 * 0.96), 100 * (0.35 + 0.59 * 0.70)),
        "centres": (cout([1, 2], [6, 7, 13, 14]), cout([1, 2, 6, 7], [13, 14])),
        "acp": (100 * (0.8 + 0.2 / 12), 100 * (0.6 + 0.4 / 4)),
        "tournoi": (7 + 3 - 1, 1023 + 10 - 1),
        "ridge": (
            mean([(x - 1) ** 2 for x in [0, 1]]),
            mean([(x - 3) ** 2 for x in [1, 2]]),
        ),
        "copies": (hypot(1, 1), max(1, 1)),
        "garantie": (0.5**6, 0.25**2),
        "gaussien": (2 * 0.5 / 1.25, 1 - 1 / 1.25),
        "debruitage": ((1 - 0.49) ** 2 / 7, (1 - 0.75) ** 2),
        "lots": (mean([-4, 2, 2, 2]), mean([-4, -4, 2])),
        "groupes": (
            mean([abs(x - 20) for x in [10, 30]]),
            mean([abs(10 - 12), abs(30 - 26)]),
        ),
        "sondage": (mean([10] * 4 + [40]), mean([10] * 3 + [40])),
        "pivot": (6 - 3 - 1, 9 - 5 - 1),
        "alertes": (100 / (1 + 999.9 / 90), 100 / (1 + 30 / 90)),
        "animer": tuple(
            sum(a + b == s for a in range(1, 7) for b in range(1, 7)) for s in (7, 8)
        ),
        "actif": (len({(0, 1), (1, 0)}), (64 - 1).bit_length()),
        "classe": tuple(
            next(i for i in range(1, 1000) if (1 - p) ** i <= 0.05)
            for p in (24 / 4096, 0.5)
        ),
        "abstention": tuple(100 * (5 - c) / 5 for c in (1, 2)),
        "reparer": (3 + 6, 3 - 6),
        "perplexite": (5 / 4, 9 / 6),
        "transport": (min((1 + 10) / 2, (40 + 29) / 2), mean([25 - 10, 40 - 25])),
        "atlas": (100 * 0.1, 100 * 0.1**2),
        "hasard": (2 * (11 + 1), 2),
        "relais": (max(two) - min(two), max(mix) - min(mix)),
        "afficheur": (100 * mean([1, 1, 1, 0, 1, 0, 1, 1, 1, 0]), 100 * (1 - 1 / 10)),
        "flux": (100 * 901 / (901 + 99), 100 * (1 - 2 * 0.5**4)),
        "fusion": (
            (100 / 4 + 110 / 16) / (1 / 4 + 1 / 16),
            4 * 0.8**2 + 16 * 0.2**2 + (0.2 * 6) ** 2,
        ),
        "pertes": (sum(z * z for z in [-1, 2, -1]), 100 * mean([1, 1, 1, 0])),
        "bases": ((3 + 1) / 2, 0.01 * 0.01 / (0.01**2 + 0.0001)),
        "derivees": (sum(a * b for a, b in zip([1, 3], [4, 6])), 2 * (5 - 6)),
        "dualite": (2 / (9 - 1), mean([1, 1, 1, 3])),
        "information": (100 * 4 * (1 / 4 - 1 / 5), sum(0.5 for _ in [0, 1])),
        "risque": (
            mean((f - y) ** 2 for f in [10, 12] for y in [8, 12]),
            100 * 9**0.5 / (9**0.5 + 1),
        ),
        "rag": (200 / 3, 300 / 4),
        "olympiades": (2 / (1 / 0.9 + 1 / 0.1), 2 ** (8 // 2 - 2)),
        "hyperloglog": (104 / 4096**0.5, 6 * 16384 / 8),
        "regression": (mean([0, 0, 12, 24]), 0.4 * mean([12, 24])),
        "svm": ((1**2 + 3**2) / 2, (2**2 + 4**2) / 2),
        "debit": (1500 * 8 / 1000, 2000 * 8 / 4),
        "norme": (hypot(3, 4), 5 + 12),
        "gradient": (1 - 0.01 * (-8), max(0, 0.2 - 0.1 * 6)),
        "cycle": ((6 + 3) % 8, (21 + 53) % 24),
        "condition": (600 / 20, 900 / 12),
        "densite": (0.1 / 0.5, 100 * (800 - 600) / 800),
        "valeurs": (2.5 + 2, -12 / 4),
        "objectif": (
            min(range(5), key=lambda w: (w - 6) ** 2),
            min((w - 8) ** 2 for w in range(1, 6)),
        ),
        "attention": (-2 * 3 * 2, 4 * 5 * int(-1 > 0)),
        "synthese": (mean(x * x for x in [-3, 3]), mean(map(abs, [-2, 0, 4]))),
        "geometrie": (98.96 - 66.33, 98.96 - 63.29),
        "bayes": (
            (min(18, 882) + min(40, 60)) / 10,
            (min(4 * 36, 1764) + min(4 * 80, 120)) / 2000,
        ),
        "manquants": (9 * 100 / 100, 100 * (8 + 200 - 180) / 200),
        "simulation": (100 * 15 / 20, 100 * (15 + 45) / (20 + 80)),
        "pearson": (
            sum(x * x * x for x in [-1, 0, 1, 0]),
            100 * mean(abs(x) > 1 for x in range(-2, 3)),
        ),
        "incertitude": (25 + 10 * 0.9, 30 - 20 * 0.8),
        "temps": (mean([2, 8, 14, 8]), 1.5 - mean([1, 1, 2, 0])),
        "neurone": (0.8 * 0.5 + 0.3 * 2 - 0.1, max(0, 0.2 - 0.9) + max(0, 0.9 - 0.2)),
        "raisonner": (100 * (1 - 0.5**2), 100 * 0.5),
        "audit": (30 * 8 / 12, 48 * 8 / (24 * 0.5)),
        "cache": (12288 * 1024 / 2**20, 3 * 12288 * 2048 / 2**20),
        "bilan": ((200 * 2 + 800 * 8) / 1000, (800 * 2 + 200 * 8) / 1000),
        "calibration": (0.8 * 5 + 0.2 * 20, abs(0.8 * (-5) + 0.2 * 20)),
        "regularisation": ((8 / 9) / 4, -4 / (2 + 9 * 2 / 3)),
        "masque": (sum(range(1, 5)), 4 + 5),
        "decode": (3 + 1, sum(range(9, 12))),
        "memoire": (8192 * 128 / 1024, (4 * 8192 - 3 * 4096) * 128 / 1024),
        "inference": (
            1 + (900 - 300) / (40 - 20),
            (3072 - 256 - 2560) * 1024 // (4 * 128),
        ),
        "mauna": (abs(y[36] - y[24] - annual(36)), gain),
    }
    questions = {c["case_id"]: c["question_assessment"] for c in bank["cases"]}
    for key, pair in values.items():
        for suffix, expected in zip(("", "_transfert"), pair, strict=True):
            actual = questions[key + suffix]["expected"]
            assert isclose(expected, actual, abs_tol=0.0005), (key, expected, actual)
    assert len(values) * 2 == 134
    print("134 résultats recalculés indépendamment")


def check_scores(bank):
    session = sessions.new_session(bank, "essai-local")
    numeric = reviews = variants = 0
    for case in bank["cases"]:
        key = case["case_id"]
        q = case["question_assessment"]
        if q["kind"] == "numeric":
            numeric += 1
            mode = "transfer" if "transfer_variant" in case else "practice"
            variants += mode == "transfer"
            for value, unit, score in [
                (q["expected"], q["unit"], 100),
                (q["expected"], "autre", 0),
                (q["expected"] + 1, q["unit"], 0),
            ]:
                attempt = sessions.submit_attempt(
                    session, bank, key, dict(response=value, unit=unit), mode=mode
                )
                assert attempt["evaluation"]["student_score"] == score
        else:
            reviews += 1
            attempt = sessions.submit_attempt(
                session,
                bank,
                key,
                dict(response="Raisonnement à examiner"),
                mode="positioning",
            )
            assert attempt["evaluation"]["status"] == "pending_review"
            assert attempt["evaluation"]["student_score"] is None
            sessions.review_attempt(
                session,
                bank,
                attempt["attempt_id"],
                reviewer="Essai",
                rationale="Reprendre les calculs",
                scores={k: 0 for k in q["criteria"]},
            )
    assert (numeric, variants, reviews) == (134, 67, 46)
    sessions.review_practical(
        session,
        bank,
        "mauna",
        reviewer="Essai",
        rationale="Essai de la grille sans production réelle",
        scores={f"preuve{i}": 0 for i in range(1, 6)},
        artifacts={"essai.txt": b"Essai technique"},
        safety_authorized=True,
        integrity_verified=True,
    )
    assert sessions.restore_session(sessions.export_session(session), bank) == session
    print(
        numeric,
        "questions numériques dont",
        variants,
        "variantes et",
        reviews,
        "réponses ouvertes contrôlées",
    )


def check_ui():
    def view():
        selected = select_bank(BANK, None, None)
        if selected:
            render_program(selected)

    app = AppTest.from_function(view).run()

    def control(items, label):
        return next(x for x in items if x.label == label)

    def submit():
        control(app.form_submit_button, "Enregistrer ma réponse").click().run()
        assert not app.exception

    def attempts():
        return next(
            x["attempts"]
            for x in app.session_state.values()
            if isinstance(x, dict) and "attempts" in x
        )

    app.file_uploader[0].upload(BANK.name, BANK.read_bytes(), "application/json").run()
    assert not app.exception and not app.error
    submit()
    assert not attempts() and app.error
    control(app.number_input, "Votre résultat").set_value(12.0)
    control(app.text_input, "Unité du résultat").set_value("ms")
    submit()
    assert attempts()[-1]["evaluation"]["student_score"] == 100
    control(app.selectbox, "Mode de travail").select("example").run()
    assert len(attempts()) == 1
    control(app.selectbox, "Mode de travail").select("transfer").run()
    assert control(app.number_input, "Votre résultat").value is None
    control(app.number_input, "Votre résultat").set_value(4000.0)
    control(app.text_input, "Unité du résultat").set_value("µs")
    submit()
    assert (
        attempts()[-1]["mode"] == "transfer"
        and attempts()[-1]["evaluation"]["student_score"] == 100
    )
    print("Import, réponse vide, exemple et transfert validés dans l’interface native")


if __name__ == "__main__":
    bank = read_bank_bytes(BANK.read_bytes())
    check_content(bank)
    check_results(bank)
    check_ui()
    check_scores(bank)
