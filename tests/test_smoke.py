"""Smoke tests for repository integrity."""

import json
import py_compile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_python_sources_compile(tmp_path: Path) -> None:
    for source in ROOT.glob("*.py"):
        py_compile.compile(
            str(source), cfile=str(tmp_path / (source.stem + ".pyc")), doraise=True
        )


def test_notebook_is_valid_json_with_cells() -> None:
    notebook = json.loads(
        (ROOT / "face_detection_colab.ipynb").read_text(encoding="utf-8")
    )
    assert notebook["nbformat"] == 4
    assert notebook["cells"]


def test_docs_and_requirements_exist() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "requirements.txt").is_file()
    assert "APA 7th" in (ROOT / "README.md").read_text(encoding="utf-8")
