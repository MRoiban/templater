from __future__ import annotations

from pathlib import Path

import pytest

from templater.core import TemplaterError, create_from_template, template_path_for


def test_template_path_uses_target_extension(tmp_path: Path) -> None:
    assert template_path_for("main.typ", tmp_path) == tmp_path / "typ.config"


def test_create_from_template_copies_matching_extension_template(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    template = config_dir / "typ.config"
    template.write_text("#set page(width: auto)\n\n", encoding="utf-8")

    target = tmp_path / "main.typ"
    result = create_from_template(target, template_dir=config_dir)

    assert target.read_text(encoding="utf-8") == "#set page(width: auto)\n\n"
    assert result.target == target
    assert result.template == template


def test_create_from_template_creates_parent_directories(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "typ.config").write_text("template\n", encoding="utf-8")

    target = tmp_path / "nested" / "main.typ"

    create_from_template(target, template_dir=config_dir)

    assert target.read_text(encoding="utf-8") == "template\n"


def test_create_from_template_requires_existing_template(tmp_path: Path) -> None:
    with pytest.raises(TemplaterError, match=r"No template found for \.typ"):
        create_from_template(tmp_path / "main.typ", template_dir=tmp_path)


def test_create_from_template_refuses_to_overwrite_without_force(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "typ.config").write_text("new\n", encoding="utf-8")
    target = tmp_path / "main.typ"
    target.write_text("old\n", encoding="utf-8")

    with pytest.raises(TemplaterError, match="already exists"):
        create_from_template(target, template_dir=config_dir)

    assert target.read_text(encoding="utf-8") == "old\n"


def test_create_from_template_overwrites_with_force(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "typ.config").write_text("new\n", encoding="utf-8")
    target = tmp_path / "main.typ"
    target.write_text("old\n", encoding="utf-8")

    create_from_template(target, template_dir=config_dir, force=True)

    assert target.read_text(encoding="utf-8") == "new\n"


def test_create_from_template_requires_extension(tmp_path: Path) -> None:
    with pytest.raises(TemplaterError, match="has no file extension"):
        create_from_template(tmp_path / "main", template_dir=tmp_path)
