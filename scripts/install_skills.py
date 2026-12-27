"""Install canonical domain skills without replacing locally edited copies."""

import argparse
import json
from pathlib import Path

CLIENTS = (".agents", ".claude", ".kiro")


def install(root: Path, *, check: bool = False) -> None:
    root = root.resolve()
    roles = json.loads((root / "agents/roles.json").read_text())["roles"]
    sources = {p.parent.name: p for p in (root / "skills").glob("*/SKILL.md")}
    required = {name for role in roles.values() for name in role.get("skills", [])}
    missing = required.difference(sources)
    if missing or not sources:
        raise ValueError(f"Missing canonical skills: {sorted(missing)}")

    pending = []
    for name, source in sorted(sources.items()):
        if source.resolve() != source:
            raise ValueError(f"Unsafe source {source}")
        data = source.read_bytes()
        header, separator, body = data.decode().partition("\n---\n")
        if (
            not separator
            or f"name: {name}" not in header.splitlines()
            or not body.strip()
        ):
            raise ValueError(f"Incomplete or mismatched skill {source}")
        for client in CLIENTS:
            path = root / client / source.relative_to(root)
            if path.resolve() != path:
                raise ValueError(f"Unsafe output {path}")
            if path.exists():
                if path.read_bytes() != data:
                    raise ValueError(f"Review local edits in {path}")
            elif check:
                raise ValueError(f"Missing installed skill {path}")
            else:
                pending.append((path, data))

    # Check every destination for conflicts before creating any new copies.
    for path, data in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    install(Path(__file__).resolve().parents[1], check=parser.parse_args().check)
