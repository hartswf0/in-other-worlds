#!/usr/bin/env python3
"""Immutable Proof-Bar Scorer for IN OTHER WORLDS_VISUAL (INV_2 & INV_3)."""
import hashlib, json, pathlib, sys

VALID_CLASSES = {
    "C1_ONTOLOGICAL_HINGES",
    "C2_GENESIS_TOPOLOGY",
    "C3_APPARATUS_SCHEMATICS",
    "C4_KINETIC_CAPTURES",
    "C5_OPERATIVE_REMAINDERS",
    "C6_WORKSHOP_REINVENTION",
}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".bmp", ".tiff"}

def verify(corpus_dir: str, genome_json: str) -> None:
    root = pathlib.Path(corpus_dir)
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and not p.name.startswith(".") and p.suffix.lower() in IMAGE_EXTS
    )
    assert files, f"BLOCKED: 0 visual files found in {root}"
    disk_hashes = {
        str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in files
    }
    genome = json.loads(pathlib.Path(genome_json).read_text(encoding="utf-8"))
    records = {r["rel_path"]: r for r in genome.get("artifacts", [])}

    missing = sorted(set(disk_hashes) - set(records))
    assert not missing, f"SILENT SKIP DETECTED ({len(missing)} files): {missing[:5]}"

    for rel_path, sha in disk_hashes.items():
        rec = records[rel_path]
        assert rec.get("sha256") == sha, f"Hash mismatch on {rel_path}"
        assert rec.get("class_id") in VALID_CLASSES, f"Invalid class on {rel_path}"
        assert len(rec.get("verbatim_transcription", "").strip()) > 0, f"Empty transcription on {rel_path}"
        swatches = rec.get("palette", [])
        assert len(swatches) == 5, f"Expected 5 LAB/HEX swatches on {rel_path}"

    print(f"PROOF BAR PASSED: {len(disk_hashes)}/{len(files)} artifacts verified, 0 silent skips.")

if __name__ == "__main__":
    verify(sys.argv[1], sys.argv[2])
