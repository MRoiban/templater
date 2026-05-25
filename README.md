# templater

Create new files from templates stored by extension in:

```text
$HOME/.config/templater/<extension>.config
```

For example, this template:

```text
$HOME/.config/templater/typ.config
```

is used when creating a `.typ` file:

```sh
templater main.typ
```

The command refuses to overwrite an existing file unless `--force` is passed.

## Install for development

```sh
python -m pip install -e ".[dev]"
```

## Usage

```sh
templater FILE
templater --force FILE
templater --config-dir /path/to/templates FILE
```
