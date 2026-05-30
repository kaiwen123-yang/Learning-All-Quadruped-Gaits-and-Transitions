#!/usr/bin/env python3
"""Verify the local AllGaits paper source without installing dependencies."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


PAPER_NAME = "2411.04787v1.pdf"


def paper_path(workspace_root: Path | None = None) -> Path:
    root = workspace_root or get_workspace_root()
    return root / "papers" / PAPER_NAME


def sha256_file(path: Path) -> str | None:
    if not path.exists():
        return None
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def estimate_pdf_page_count(path: Path) -> int | None:
    if not path.exists():
        return None
    try:
        data = path.read_bytes()
    except OSError:
        return None
    matches = re.findall(rb"/Type\s*/Page\b", data)
    return len(matches) or None


def verify(workspace_root: Path | None = None) -> dict[str, object]:
    path = paper_path(workspace_root)
    exists = path.exists()
    stat = path.stat() if exists else None
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "exists": exists,
        "path": str(path),
        "size_bytes": stat.st_size if stat else None,
        "sha256": sha256_file(path),
        "mtime": datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds") if stat else None,
        "page_count_if_available": estimate_pdf_page_count(path),
        "page_count_method": "stdlib regex /Type /Page estimate" if exists else None,
    }


def main() -> int:
    payload = verify()
    report_path = workspace_subdir("reports") / "paper_source_verification.json"
    log_path = workspace_subdir("logs") / "paper_source_verification.log"
    report_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    log_path.write_text(
        "\n".join(
            [
                f"generated={payload['generated']}",
                f"exists={payload['exists']}",
                f"path={payload['path']}",
                f"size_bytes={payload['size_bytes']}",
                f"sha256={payload['sha256']}",
                f"page_count_if_available={payload['page_count_if_available']}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Paper source verification JSON: {report_path}")
    print(f"Paper source verification log: {log_path}")
    return 0 if payload["exists"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
