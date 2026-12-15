"""Composition de la partie VIII du guide de mathématiques de l'IA."""

import re
import pymupdf as pdf

TITLE = "VIII   Comprendre les Transformers et l’inférence"
CHAPTERS = [
    [161, "Calculer l’attention", "attention_et_transformer_fr.md"],
    [167, "Générer un jeton à la fois", "generation_autoregressive_fr.md"],
    [171, "Dimensionner le cache KV", "dimensionner_le_cache_kv_fr.md"],
    [177, "Évaluer le coût de l’inférence", "cout_inference_transformer_fr.md"],
]
ATELIERS = [
    [161, 166, "tp_attention_causale_fr.ipynb"],
    [167, 170, "tp_decodage_avec_cache_fr.ipynb"],
    [171, 180, "tp_budget_et_inference_fr.ipynb"],
    [171, 180, "simulateur_cache_kv_fr.py"],
]
FIGURES = [
    [161, "transformer_projections_qkv_fr.svg"],
    [162, "transformer_echelle_scores_fr.svg"],
    [163, "transformer_masque_causal_fr.svg"],
    [164, "transformer_poids_et_sorties_fr.svg"],
    [165, "transformer_multi_tetes_fr.svg"],
    [167, "transformer_decodage_fr.svg"],
    [168, "transformer_paire_ajoutee_fr.svg"],
    [169, "transformer_masque_suffixe_fr.svg"],
    [171, "transformer_octets_par_couche_fr.svg"],
    [172, "transformer_partage_tetes_fr.svg"],
    [173, "transformer_memoire_architectures_fr.svg"],
    [174, "transformer_blocs_pagination_fr.svg"],
    [175, "transformer_prefixe_commun_fr.svg"],
    [177, "transformer_cout_incremental_fr.svg"],
    [178, "transformer_softmax_blocs_fr.svg"],
]
FILES = [name for _, name in FIGURES] + [name for _, _, name in ATELIERS]


def lines_of(text):
    row = ""
    for word in text.split():
        trial = (row + " " + word).strip()
        if pdf.get_text_length(trial.replace("’", "'"), fontsize=11.5) > 450:
            yield row
            row = word
        else:
            row = trial
    yield row


def render(d, books, line, web):
    assert len(d) == 160
    for _ in range(20):
        d.new_page(width=d[0].rect.width, height=d[0].rect.height)
    for name in FILES:
        ref = d.embfile_add(name, (books / name).read_bytes(), desc=name)
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(ref, "Params/" + key, "(D:20261215)")
    outline = [[1, TITLE, 161]]
    for i, (start, label, source) in enumerate(CHAPTERS):
        outline.append([2, label, start])
        pages = (books / source).read_text().strip().split("\n\n")
        assert start + len(pages) == (CHAPTERS[i + 1][0] if i < 3 else 181)
        for n, body in enumerate(pages, start):
            p = d[n - 1]
            title, *content = body.splitlines()
            title = title.removeprefix("# ")
            outline.append([3, title, n])
            line(
                p,
                60,
                46,
                f"VIII   /   {label.upper()}",
                10,
                True,
                color=(0, 0.39, 0.39),
            )
            line(
                p,
                60,
                82,
                title,
                min(21, 470 / pdf.get_text_length(title, fontname="hebo", fontsize=1)),
                True,
            )
            y = 112
            foot = 733
            for row in content:
                if row.startswith("!["):
                    name = row.split("](")[1][:-1]
                    assert [n, name] in FIGURES
                    with (
                        pdf.open(books / name) as svg,
                        pdf.open(stream=svg.convert_to_pdf(), filetype="pdf") as src,
                    ):
                        p.show_pdf_page(pdf.Rect(60, y - 8, 535, y + 142), src, 0)
                    y += 164
                elif row.startswith("["):
                    match = re.fullmatch(r"\[(.+)\]\((https://.+)\)", row)
                    line(p, 60, foot, match[1], 9, True, target=match[2])
                    foot += 16
                elif row.startswith("## "):
                    line(p, 60, y + 3, row[3:], 13, True)
                    y += 26
                elif row.startswith("> "):
                    p.draw_rect(
                        (60, y - 13, 534, y + 8), color=None, fill=(0.9, 0.96, 0.96)
                    )
                    line(p, 69, y + 1, row[2:], 11, True)
                    y += 30
                else:
                    answer = row.startswith("**Corrigé.**")
                    rows = list(lines_of(row.replace("**", "")))
                    if answer:
                        p.draw_rect(
                            (60, y - 13, 534, y + 17 * len(rows) - 8),
                            color=None,
                            fill=(0.94, 0.97, 0.99),
                        )
                    for part in rows:
                        line(p, 69 if answer else 60, y, part, 11.5)
                        y += 17
                    y += 9
            assert y <= 737 and foot <= 765, (n, y, foot)
            for lo, hi, name in ATELIERS:
                if lo <= n <= hi:
                    script = name.endswith(".py")
                    line(
                        p,
                        310 if script else 60,
                        775,
                        "Simuler le cache KV"
                        if script
                        else "Ouvrir le notebook Python",
                        10,
                        True,
                        target=web + name,
                    )
            line(p, 60, 809, "Mathématiques de l’IA", 8.6)
            line(p, 518, 809, str(n), 9, True)
    return outline
