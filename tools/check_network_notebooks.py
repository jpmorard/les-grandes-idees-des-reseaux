"""Replay the released simulation notebooks twice in separate Jupyter kernels."""

from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any

import nbformat
from nbclient import NotebookClient

from network_simulation_labs.notebook_contracts import NOTEBOOK_PATHS, validate_notebook


OBJECT_REPR = re.compile(r"(<__main__\.[A-Za-z_]\w* at )0x[0-9a-fA-F]+(>)")


def replay(notebook: dict[str, Any], workdir: str) -> list:
    document = nbformat.reads(json.dumps(notebook), as_version=4)
    NotebookClient(
        document,
        timeout=60,
        kernel_name="python3",
        resources={"metadata": {"path": workdir}},
    ).execute()
    outputs = [cell.outputs for cell in document.cells if cell.cell_type == "code"]
    for cell_outputs in outputs:
        for output in cell_outputs:
            data = output.get("data", {})
            plain = data.get("text/plain")
            if isinstance(plain, str) and OBJECT_REPR.fullmatch(plain):
                data["text/plain"] = OBJECT_REPR.sub(r"\g<1><adresse>\2", plain)
    return outputs


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="reseaux-notebooks-") as directory:
        os.environ["JUPYTER_RUNTIME_DIR"] = str(Path(directory) / "runtime")
        for path in NOTEBOOK_PATHS:
            notebook = validate_notebook(path)
            outputs = []
            for _ in range(2):
                with tempfile.TemporaryDirectory(dir=directory) as workdir:
                    outputs.append(replay(notebook, workdir))
            if not any(outputs[0]):
                raise AssertionError(f"{path.name} : aucune sortie à comparer")
            if outputs[0] != outputs[1]:
                raise AssertionError(f"{path.name} : sorties différentes entre les deux exécutions")
            print(f"{path.name} : deux exécutions concordantes")


if __name__ == "__main__":
    main()
