from __future__ import annotations

from pathlib import Path

from templater import cli


def test_cli_creates_file_from_extension_template(tmp_path: Path, capsys) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    template = config_dir / "typ.config"
    template.write_text("hello\n", encoding="utf-8")

    target = tmp_path / "main.typ"

    result = cli.main(["--config-dir", str(config_dir), str(target)])

    assert result == 0
    assert target.read_text(encoding="utf-8") == "hello\n"
    assert f"Created {target} from {template}" in capsys.readouterr().out


def test_cli_returns_error_for_missing_template(tmp_path: Path, capsys) -> None:
    result = cli.main(["--config-dir", str(tmp_path), str(tmp_path / "main.typ")])

    assert result == 1
    assert "No template found for .typ" in capsys.readouterr().err
