"""Go2 asset metadata for static task-registration smoke checks."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .asset_paths import get_go2_usd_path, get_normalized_go2_urdf


@dataclass(frozen=True)
class Go2AssetConfig:
    prim_path: str = "/World/Go2"
    usd_env: str = "GO2_USD_PATH"
    normalized_urdf_env: str = "NORMALIZED_GO2_URDF"

    @property
    def usd_path(self) -> str:
        return str(get_go2_usd_path())

    @property
    def normalized_urdf_path(self) -> str:
        return str(get_normalized_go2_urdf())

    def to_dict(self) -> dict[str, object]:
        payload = asdict(self)
        payload["usd_path"] = self.usd_path
        payload["normalized_urdf_path"] = self.normalized_urdf_path
        return payload


GO2_ASSET_CONFIG = Go2AssetConfig()
