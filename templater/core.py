from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


DEFAULT_CONFIG_DIR = Path("~/.config/templater")


class TemplaterError(RuntimeError):
    """Raised when a requested template operation cannot be completed."""


@dataclass(frozen=True)
class CreateResult:
    target: Path
    template: Path


def config_dir(path: str | Path | None = None) -> Path:
    if path is None:
        return DEFAULT_CONFIG_DIR.expanduser()
    return Path(path).expanduser()


def extension_for(target: Path) -> str:
    suffix = target.suffix
    if not suffix:
        raise TemplaterError(f"{target} has no file extension")
    return suffix[1:]


def template_path_for(target: str | Path, template_dir: str | Path | None = None) -> Path:
    target_path = Path(target)
    extension = extension_for(target_path)
    return config_dir(template_dir) / f"{extension}.config"


def create_from_template(
    target: str | Path,
    *,
    template_dir: str | Path | None = None,
    force: bool = False,
) -> CreateResult:
    target_path = Path(target)
    template_path = template_path_for(target_path, template_dir)

    if not template_path.is_file():
        raise TemplaterError(f"No template found for .{extension_for(target_path)} at {template_path}")
    if target_path.exists() and not force:
        raise TemplaterError(f"{target_path} already exists. Use --force to overwrite it")

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_bytes(template_path.read_bytes())
    return CreateResult(target=target_path, template=template_path)
