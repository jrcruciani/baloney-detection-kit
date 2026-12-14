from pathlib import Path


def test_prompt_catalog_mirror_matches_packaged_catalog():
    root = Path(__file__).resolve().parents[1]
    framework_catalog = root / "prompts" / "diagnosis" / "catalog.yaml"
    packaged_catalog = root / "src" / "bdk" / "data" / "prompts.yaml"

    assert framework_catalog.read_text(encoding="utf-8") == packaged_catalog.read_text(
        encoding="utf-8"
    )


def test_pinned_diagnostic_snapshot():
    import hashlib
    import json

    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "prompts/diagnosis/upstream.json").read_text())
    for path, digest in manifest["sha256"].items():
        assert hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, path
    assert len(list((root / "prompts/diagnosis/cards").glob("*.md"))) == 19
