#!/usr/bin/env python3
"""Inspect local Isaac Sim / Isaac Lab URDF importer APIs without launching Isaac Sim."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
import json
import os
from pathlib import Path
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]


@dataclass
class SourceHit:
    path: str
    line: int
    text: str


KEYWORDS = [
    "urdf",
    "import_robot",
    "UrdfImporter",
    "omni.importer.urdf",
    "isaacsim.asset.importer.urdf",
    "omni.kit.commands.execute",
    "URDFCreateImportConfig",
    "URDFParseFile",
    "URDFImportRobot",
    "UrdfConverter",
    "UrdfConverterCfg",
]


def _workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT", "/home/kaiwen/allgaits_workspace"))


def _roots() -> list[Path]:
    roots = [
        _workspace_root() / "external/IsaacLab/scripts/tools",
        _workspace_root() / "external/IsaacLab/source/isaaclab/isaaclab/sim/converters",
        _workspace_root() / "external/IsaacLab/source/isaaclab/test/sim",
        Path(sys.prefix) / "lib/python3.11/site-packages/isaacsim/exts/isaacsim.asset.importer.urdf",
    ]
    return [root for root in roots if root.exists()]


def _scan_text_file(path: Path) -> list[SourceHit]:
    hits: list[SourceHit] = []
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return hits
    for index, line in enumerate(lines, start=1):
        lowered = line.lower()
        if any(keyword.lower() in lowered for keyword in KEYWORDS):
            hits.append(SourceHit(str(path), index, line.strip()))
    return hits


def _scan() -> tuple[list[SourceHit], list[str], list[str]]:
    hits: list[SourceHit] = []
    examples: list[str] = []
    extensions: list[str] = []
    for root in _roots():
        for path in root.rglob("*"):
            if path.is_dir():
                if path.name in {"__pycache__", ".pytest_cache"}:
                    continue
                if "test" in path.parts:
                    examples.append(str(path))
                continue
            lower_name = path.name.lower()
            if "extension.toml" == lower_name:
                text = path.read_text(encoding="utf-8", errors="replace")
                if "urdf" in text.lower():
                    extensions.append(str(path))
            if lower_name.endswith((".py", ".toml", ".md")):
                hits.extend(_scan_text_file(path))
            if "test" in str(path).lower() and "urdf" in str(path).lower():
                examples.append(str(path))
    return hits, sorted(set(examples)), sorted(set(extensions))


def inspect() -> dict[str, object]:
    hits, examples, extensions = _scan()
    text_blob = "\n".join(hit.text for hit in hits)
    importer_api_found = all(
        token in text_blob
        for token in ["UrdfConverter", "UrdfConverterCfg", "URDFCreateImportConfig", "URDFImportRobot"]
    ) and "isaacsim.asset.importer.urdf" in text_blob

    command_names = sorted(
        token
        for token in ["URDFCreateImportConfig", "URDFParseFile", "URDFImportRobot"]
        if token in text_blob
    )
    python_modules = []
    if "isaaclab.sim.converters" in text_blob or "UrdfConverter" in text_blob:
        python_modules.append("isaaclab.sim.converters.UrdfConverter")
        python_modules.append("isaaclab.sim.converters.UrdfConverterCfg")
    if "isaacsim.asset.importer.urdf" in text_blob:
        python_modules.append("isaacsim.asset.importer.urdf")

    recommended = (
        "Use Isaac Lab's official UrdfConverter/UrdfConverterCfg after AppLauncher startup."
        if importer_api_found
        else "unclear"
    )
    uncertainty: list[str] = []
    if importer_api_found:
        uncertainty.append("Importer API is source-visible, but runtime conversion still requires Isaac app startup and extension loading.")
    else:
        uncertainty.append("Required importer commands or converter wrapper not found together.")

    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed",
        "importer_api_found": importer_api_found,
        "extension_names": ["isaacsim.asset.importer.urdf"] if "isaacsim.asset.importer.urdf" in text_blob else [],
        "extension_files": extensions,
        "command_names": command_names,
        "python_modules": sorted(set(python_modules)),
        "example_paths": examples[:80],
        "recommended_import_method": recommended,
        "uncertainty": uncertainty,
        "source_locations": [asdict(hit) for hit in hits[:220]],
    }


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Isaac Sim URDF Importer API Inspection",
        "",
        f"Generated: {payload['generated']}",
        "",
        f"- Importer API found: `{payload['importer_api_found']}`",
        f"- Extension names: `{payload['extension_names']}`",
        f"- Command names: `{payload['command_names']}`",
        f"- Python modules: `{payload['python_modules']}`",
        f"- Recommended import method: `{payload['recommended_import_method']}`",
        f"- Uncertainty: `{payload['uncertainty']}`",
        "",
        "## Example Paths",
        "",
    ]
    for path in payload["example_paths"][:40]:
        lines.append(f"- `{path}`")
    lines.extend(["", "## Source Locations", ""])
    for item in payload["source_locations"][:80]:
        lines.append(f"- `{item['path']}:{item['line']}`: `{item['text']}`")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    payload = inspect()
    workspace = _workspace_root()
    report_dir = workspace / "reports/go2_import_debug"
    log_dir = workspace / "logs/go2_import_debug"
    report_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "urdf_importer_api_inspection.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (report_dir / "urdf_importer_api_inspection.md").write_text(render_markdown(payload), encoding="utf-8")
    (log_dir / "urdf_importer_api_inspection.log").write_text(
        "\n".join(f"{key}={value}" for key, value in payload.items()) + "\n", encoding="utf-8"
    )
    print(render_markdown(payload))
    return 0 if payload["importer_api_found"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
