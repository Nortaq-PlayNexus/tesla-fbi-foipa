#!/usr/bin/env python3
"""Verify the preserved Tesla acquisition and repository copies.

The verifier is intentionally read-only with respect to the acquisition. It
can write a baseline JSON file in the repository when requested; subsequent
checks compare every source raw/text file's size, mtime, and SHA-256 against
that baseline.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = Path("C:/Users/PlayNexus/tesla")
PDFS = (
    ("Nikola_Tesla_Part_01.pdf", 249),
    ("Nikola_Tesla_Part_02.pdf", 41),
    ("Nikola_Tesla_Part_03_Final.pdf", 64),
)
SOURCE_FILE_COUNTS = {"raw": 745, "text": 107}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_hash_file(path: Path) -> dict[str, str]:
    pattern = re.compile(r"^([0-9a-f]{64})\s+\*?(.+?)\s*$", re.IGNORECASE)
    result: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.match(line)
        if match:
            result[match.group(2)] = match.group(1).lower()
    return result


def pdfinfo(path: Path) -> dict[str, str]:
    completed = subprocess.run(
        ["pdfinfo", str(path)],
        check=True,
        capture_output=True,
        text=True,
    )
    result: dict[str, str] = {}
    for line in completed.stdout.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip()
    return result


def source_snapshot(source: Path) -> dict[str, object]:
    files: list[dict[str, object]] = []
    for section in ("raw", "text"):
        directory = source / section
        for path in sorted(p for p in directory.rglob("*") if p.is_file()):
            stat = path.stat()
            files.append(
                {
                    "path": path.relative_to(source).as_posix(),
                    "size": stat.st_size,
                    "mtime_ns": stat.st_mtime_ns,
                    "sha256": sha256(path),
                }
            )
    return {
        "source_root": str(source),
        "scope": ["raw", "text"],
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "files": files,
    }


def check_source_snapshot(source: Path, baseline_path: Path) -> None:
    expected = json.loads(baseline_path.read_text(encoding="utf-8"))
    actual = source_snapshot(source)
    expected_files = {item["path"]: item for item in expected["files"]}
    actual_files = {item["path"]: item for item in actual["files"]}
    if expected_files.keys() != actual_files.keys():
        missing = sorted(expected_files.keys() - actual_files.keys())
        added = sorted(actual_files.keys() - expected_files.keys())
        raise AssertionError(f"source file set changed; missing={missing[:5]} added={added[:5]}")
    changed = []
    for name in sorted(expected_files):
        before = expected_files[name]
        now = actual_files[name]
        if (
            before["size"] != now["size"]
            or before["mtime_ns"] != now["mtime_ns"]
            or before["sha256"] != now["sha256"]
        ):
            changed.append(name)
    if changed:
        raise AssertionError(f"source raw/text files changed: {changed[:10]}")
    print(f"PASS source baseline unchanged: {len(actual_files)} raw/text files")


def check_repository(source: Path) -> None:
    for section, expected_count in SOURCE_FILE_COUNTS.items():
        actual_count = sum(
            path.is_file() for path in (source / section).rglob("*")
        )
        assert actual_count == expected_count, (
            f"{section} file count mismatch: {actual_count}"
        )
        print(f"PASS source {section} file count: {actual_count}")

    source_hashes = parse_hash_file(ROOT / "logs" / "hashes.txt")
    release_hashes = parse_hash_file(ROOT / "release" / "SHA256SUMS")
    total_pages = 0
    for name, expected_pages in PDFS:
        source_pdf = source / "raw" / name
        release_pdf = ROOT / "release" / name
        actual_source_hash = sha256(source_pdf)
        actual_release_hash = sha256(release_pdf)
        recorded_source_hash = source_hashes.get(f"raw/{name}")
        recorded_release_hash = release_hashes.get(f"release/{name}")
        assert recorded_source_hash == actual_source_hash, f"source manifest mismatch: {name}"
        assert recorded_release_hash == actual_release_hash, f"release manifest mismatch: {name}"
        assert actual_source_hash == actual_release_hash, f"PDF copy mismatch: {name}"
        assert source_pdf.read_bytes() == release_pdf.read_bytes(), f"PDF bytes differ: {name}"
        assert source_pdf.stat().st_mtime_ns == release_pdf.stat().st_mtime_ns, (
            f"PDF mtime differs: {name}"
        )
        info = pdfinfo(release_pdf)
        pages = int(info["Pages"])
        assert pages == expected_pages, f"page count mismatch: {name}: {pages}"
        reported_size = int(info["File size"].split()[0])
        assert reported_size == release_pdf.stat().st_size, (
            f"pdfinfo size mismatch: {name}"
        )
        assert release_pdf.read_bytes()[:5] == b"%PDF-", f"not a PDF: {name}"
        total_pages += pages
        print(f"PASS PDF identity: {name} ({pages} pages, {actual_release_hash})")
    assert total_pages == 354, f"unexpected total pages: {total_pages}"
    print("PASS PDF page total: 354")

    exact_transcripts = (
        ("transcripts/part1_full.txt", source / "text" / "part1_full.txt", 14051),
        ("transcripts/part2_full.txt", source / "text" / "part2_full.txt", 2764),
        ("transcripts/pp55-59.txt", source / "text" / "pp55-59.txt", None),
        (
            "transcripts/ia-FBI-Tesla1_djvu.txt",
            source / "text" / "ia-FBI-Tesla1_djvu.txt",
            None,
        ),
    )
    for repository_name, source_path, expected_lines in exact_transcripts:
        repository_path = ROOT / repository_name
        assert repository_path.read_bytes() == source_path.read_bytes(), (
            f"transcript bytes differ: {repository_name}"
        )
        assert repository_path.stat().st_mtime_ns == source_path.stat().st_mtime_ns, (
            f"transcript mtime differs: {repository_name}"
        )
        if expected_lines is not None:
            actual_lines = len(repository_path.read_bytes().splitlines())
            assert actual_lines == expected_lines, (
                f"transcript line count mismatch: {repository_name}"
            )
        print(f"PASS transcript identity: {repository_name}")

    p3_source_files = sorted((source / "raw" / "p3").glob("pg-*.txt"))
    p3_page_files = sorted((source / "raw" / "p3").glob("pg-*.png"))
    assert len(p3_page_files) == 64, f"unexpected Part 03 page image count: {len(p3_page_files)}"
    expected_p3 = b"".join(path.read_bytes() for path in p3_source_files)
    actual_p3 = (ROOT / "transcripts" / "part3_full.txt").read_bytes()
    assert actual_p3 == expected_p3, "Part 03 concatenated transcript differs"
    assert len(p3_source_files) == 63, f"unexpected Part 03 OCR file count: {len(p3_source_files)}"
    assert len(actual_p3.splitlines()) == 3617, "unexpected Part 03 line count"
    assert (source / "raw" / "p3" / "pg-43.txt").stat().st_size == 0
    assert not (source / "raw" / "p3" / "pg-44.txt").exists()
    print(
        "PASS Part 03 transcript concatenation: 64 page images; 63 existing OCR "
        "files; pg-43 zero-byte; pg-44 absent"
    )

    assert not (ROOT / "raw").exists(), "source raw directory copied into repository"
    assert not (ROOT / "text").exists(), "source text directory copied into repository"

    repo_files = [
        path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts
    ]
    repo_bytes = sum(path.stat().st_size for path in repo_files)
    print(f"INFO repository working-tree files: {len(repo_files)}; bytes: {repo_bytes}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--write-baseline", type=Path)
    parser.add_argument("--check-baseline", type=Path)
    args = parser.parse_args()

    source = args.source.resolve()
    assert source.is_dir(), f"source directory missing: {source}"
    if args.write_baseline:
        snapshot = source_snapshot(source)
        target = args.write_baseline
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
        print(f"WROTE source baseline: {target} ({len(snapshot['files'])} files)")
    if args.check_baseline:
        check_source_snapshot(source, args.check_baseline)
    check_repository(source)
    print("VERIFICATION PASS")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print(f"VERIFICATION FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
