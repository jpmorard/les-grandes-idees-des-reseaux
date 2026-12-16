"""Composition des chapitres illustrés du guide de mathématiques de l’IA."""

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


EXPONENT = re.compile(r"<sup>([a-zA-Z0-9]+)</sup>")


def typeset(line, page, x, y, text, size, bold=False):
    """Conserver les exposants des formules Markdown dans la version PDF."""
    if "<sup>" not in text:
        line(page, x, y, text, size, bold)
        return
    font = pdf.Font(fontname="hebo" if bold else "helv")
    text = text.replace("’", "'").replace("–", "-").replace("—", "-")
    for i, part in enumerate(EXPONENT.split(text)):
        if part:
            raised = i % 2
            em = size * 0.72 if raised else size
            line(page, x, y - 0.4 * size * raised, part, em, bold)
            # Mesurer les glyphes rendus, même après un accent ou le signe ×.
            x += font.text_length(part, fontsize=em) + 0.35


def lines_of(text):
    row = ""
    for word in text.split():
        trial = (row + " " + word).strip()
        visible = EXPONENT.sub(r"\1", trial).replace("’", "'")
        if pdf.get_text_length(visible, fontsize=11.5) > 450:
            yield row
            row = word
        else:
            row = trial
    yield row


def render(d, books, line, web):
    return render_chapters(
        d, books, line, web, TITLE, CHAPTERS, ATELIERS, FIGURES, "20261215"
    )


def render_chapters(
    d, books, line, web, title_part, chapters, labs, figures, date, height=150
):
    """Composer les chapitres illustrés et joindre les fichiers de leurs ateliers."""
    first = chapters[0][0]
    last = max(end for _, end, _ in labs)
    assert len(d) == first - 1
    for _ in range(first, last + 1):
        d.new_page(width=d[0].rect.width, height=d[0].rect.height)
    for name in [name for _, name in figures] + [name for _, _, name in labs]:
        ref = d.embfile_add(name, (books / name).read_bytes(), desc=name)
        for key in ("CreationDate", "ModDate"):
            d.xref_set_key(ref, "Params/" + key, f"(D:{date})")
    outline = [[1, title_part, first]]
    for i, (start, label, source) in enumerate(chapters):
        outline.append([2, label, start])
        pages = re.split(r"\n\n(?=# )", (books / source).read_text().strip())
        assert start + len(pages) == (
            chapters[i + 1][0] if i + 1 < len(chapters) else last + 1
        )
        for n, body in enumerate(pages, start):
            p = d[n - 1]
            title, *content = (row for row in body.splitlines() if row.strip())
            title = title.removeprefix("# ")
            outline.append([3, title, n])
            line(
                p,
                60,
                46,
                f"{title_part.split()[0]}   /   {label.upper()}",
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
                    assert [n, name] in figures
                    with (
                        pdf.open(books / name) as svg,
                        pdf.open(stream=svg.convert_to_pdf(), filetype="pdf") as src,
                    ):
                        p.show_pdf_page(
                            pdf.Rect(60, y - 8, 535, y - 8 + height), src, 0
                        )
                    y += height + 14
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
                    typeset(line, p, 69, y + 1, row[2:], 11, True)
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
                        typeset(line, p, 69 if answer else 60, y, part, 11.5)
                        y += 17
                    y += 9
            assert y <= 737 and foot <= 765, (n, y, foot)
            for lo, hi, name in labs:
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
