#!/usr/bin/env python3
"""Build a local Isaac Lab dependency metadata map without importing Isaac Lab."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
import json
import os
from pathlib import Path
import re
from typing import Iterable


REQUIREMENT_RE = re.compile(
    r"""["']([A-Za-z0-9_.-]+(?:\[[A-Za-z0-9_,.-]+\])?\s*(?:==|>=|<=|~=|<|>|!=)[^"']+)["']"""
)
BARE_PACKAGE_RE = re.compile(r"""["']([A-Za-z0-9_.-]+)["']""")
COMMENT_RE = re.compile(r"#.*$")

KNOWN_MODULES = {
    "flatdict": ["flatdict"],
    "gymnasium": ["gymnasium"],
    "hidapi": ["hid"],
    "isaaclab": ["isaaclab"],
    "prettytable": ["prettytable"],
    "psutil": ["psutil"],
    "packaging": ["packaging"],
    "rsl-rl-lib": ["rsl_rl"],
    "rl-games": ["rl_games"],
    "skrl": ["skrl"],
}


@dataclass(frozen=True)
class DependencyEntry:
    package: str
    version_constraint: str
    source_file: str
    comments: str
    likely_modules: list[str]


def _repo_root() -> Path:
    return Path(os.environ.get("ALLGAITS_REPO_ROOT", Path(__file__).resolve().parents[1]))


def _workspace_root() -> Path:
    if value := os.environ.get("CANONICAL_WORKSPACE_ROOT"):
        return Path(value)
    if value := os.environ.get("ALLGAITS_WORKSPACE_ROOT"):
        return Path(value)
    return Path("/home/kaiwen/allgaits_workspace").resolve()


def _isaaclab_root() -> Path:
    if value := os.environ.get("ISAACLAB_ROOT"):
        return Path(value)
    return _workspace_root() / "external" / "IsaacLab"


def _candidate_files(isaaclab_root: Path) -> list[Path]:
    files: list[Path] = []
    for path in [
        isaaclab_root / "source" / "isaaclab" / "setup.py",
        isaaclab_root / "pyproject.toml",
    ]:
        if path.exists():
            files.append(path)
    source_root = isaaclab_root / "source"
    if source_root.exists():
        files.extend(sorted(source_root.glob("*/setup.py")))
        files.extend(sorted(source_root.glob("*/config/extension.toml")))
    files.extend(sorted(isaaclab_root.rglob("requirements*.txt")))
    seen: set[Path] = set()
    unique: list[Path] = []
    for path in files:
        resolved = path.resolve()
        if resolved not in seen:
            unique.append(path)
            seen.add(resolved)
    return unique


def _split_requirement(raw: str) -> tuple[str, str]:
    clean = raw.strip().strip(",")
    package = re.split(r"\s*(?:==|>=|<=|~=|<|>|!=)", clean, maxsplit=1)[0]
    package = package.split("[", maxsplit=1)[0].strip()
    return package, clean


def _extract_from_text(path: Path, text: str) -> Iterable[tuple[str, str, str]]:
    if path.name == "setup.py":
        name_match = re.search(r"""name\s*=\s*["']([A-Za-z0-9_.-]+)["']""", text)
        extension_toml = path.parent / "config" / "extension.toml"
        if name_match and extension_toml.exists():
            try:
                extension_text = extension_toml.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                extension_text = extension_toml.read_text(encoding="utf-8", errors="replace")
            version_match = re.search(r"""version\s*=\s*["']([^"']+)["']""", extension_text)
            if version_match:
                package = name_match.group(1)
                yield package, f"{package}=={version_match.group(1)}", "local editable extension"

    for match in REQUIREMENT_RE.finditer(text):
        raw = match.group(1)
        package, constraint = _split_requirement(raw)
        yield package, constraint, "quoted requirement"

    if path.name.startswith("requirements"):
        for line in text.splitlines():
            clean = COMMENT_RE.sub("", line).strip()
            if not clean or clean.startswith(("-", "--")):
                continue
            if re.search(r"==|>=|<=|~=|<|>|!=", clean):
                package, constraint = _split_requirement(clean)
                yield package, constraint, "requirements line"

    if path.name == "extension.toml":
        for match in BARE_PACKAGE_RE.finditer(text):
            package = match.group(1).strip()
            if package in KNOWN_MODULES:
                yield package, package, "extension bare package"


def build_metadata_map(isaaclab_root: Path) -> list[DependencyEntry]:
    entries: dict[tuple[str, str, str], DependencyEntry] = {}
    for path in _candidate_files(isaaclab_root):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="utf-8", errors="replace")
        for package, constraint, comment in _extract_from_text(path, text):
            normalized = package.lower().replace("_", "-")
            modules = KNOWN_MODULES.get(normalized, [normalized.replace("-", "_")])
            rel_source = str(path)
            key = (normalized, constraint, rel_source)
            entries[key] = DependencyEntry(
                package=normalized,
                version_constraint=constraint,
                source_file=rel_source,
                comments=comment,
                likely_modules=modules,
            )
    return sorted(entries.values(), key=lambda item: (item.package, item.source_file, item.version_constraint))


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Isaac Lab Dependency Metadata Map",
        "",
        f"Generated: {payload['generated']}",
        "",
        f"- Isaac Lab root: `{payload['isaaclab_root']}`",
        f"- Isaac Lab root exists: `{payload['isaaclab_root_exists']}`",
        f"- Metadata files scanned: `{payload['metadata_file_count']}`",
        f"- Dependency entries: `{payload['dependency_entry_count']}`",
        "",
        "## Module Mapping Gate",
        "",
    ]
    module_map = payload["module_map"]
    assert isinstance(module_map, dict)
    for module, entries in sorted(module_map.items()):
        lines.append(f"### `{module}`")
        if entries:
            for entry in entries:
                lines.append(
                    "- "
                    f"package=`{entry['package']}`, "
                    f"constraint=`{entry['version_constraint']}`, "
                    f"source=`{entry['source_file']}`"
                )
        else:
            lines.append("- no local metadata entry")
        lines.append("")
    lines.extend(
        [
            "## Safety Notes",
            "",
            "- This script parses local metadata only and does not import Isaac Lab.",
            "- Unknown missing modules must not be installed from module names alone.",
            "- packaging and psutil remain resolver-diagnosis-only unless runtime explicitly fails on them.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    workspace_root = _workspace_root()
    report_dir = workspace_root / "reports"
    log_dir = workspace_root / "logs"
    report_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)

    isaaclab_root = _isaaclab_root()
    entries = build_metadata_map(isaaclab_root)
    metadata_files = _candidate_files(isaaclab_root)
    module_map: dict[str, list[dict[str, object]]] = {}
    for module in sorted({module for modules in KNOWN_MODULES.values() for module in modules}):
        module_map[module] = [asdict(entry) for entry in entries if module in entry.likely_modules]
    payload: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "repo_root": str(_repo_root()),
        "workspace_root": str(workspace_root),
        "isaaclab_root": str(isaaclab_root),
        "isaaclab_root_exists": isaaclab_root.exists(),
        "metadata_files": [str(path) for path in metadata_files],
        "metadata_file_count": len(metadata_files),
        "dependency_entry_count": len(entries),
        "dependencies": [asdict(entry) for entry in entries],
        "module_map": module_map,
        "hidapi_exact_pin_confirmed": any(
            entry.package == "hidapi" and entry.version_constraint == "hidapi==0.14.0.post2"
            for entry in entries
        ),
    }
    (report_dir / "isaaclab_dependency_metadata_map.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (report_dir / "isaaclab_dependency_metadata_map.md").write_text(
        render_markdown(payload),
        encoding="utf-8",
    )
    log_lines = [
        f"generated={payload['generated']}",
        f"isaaclab_root={payload['isaaclab_root']}",
        f"metadata_file_count={payload['metadata_file_count']}",
        f"dependency_entry_count={payload['dependency_entry_count']}",
        f"hidapi_exact_pin_confirmed={payload['hidapi_exact_pin_confirmed']}",
    ]
    (log_dir / "isaaclab_dependency_metadata_map.log").write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    for line in log_lines:
        print(line)
    return 0 if payload["hidapi_exact_pin_confirmed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
