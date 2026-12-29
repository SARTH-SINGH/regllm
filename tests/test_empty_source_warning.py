from __future__ import annotations

import warnings
from pathlib import Path

from regllm.pipeline import load_provisions
from regllm.sources.local import LocalTextAdapter


def test_empty_source_directory_emits_warning_with_path(tmp_path: Path) -> None:
    empty_dir = tmp_path / "pdfs_only"
    empty_dir.mkdir()
    (empty_dir / "rule.pdf").write_bytes(b"%PDF-1.4")

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        provisions = load_provisions([LocalTextAdapter(empty_dir)])

    assert provisions == []
    assert len(caught) == 1
    assert str(empty_dir) in str(caught[0].message)
    assert "no readable provisions" in str(caught[0].message)
