"""Render local, read-only role adapters without replacing user edits."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = "Generated from agents/roles.json"


def render(source):
    for role, item in source["roles"].items():
        name = "ml-" + role
        description = item["description"]
        prompt = source["contract"] + "\n\n" + item["instructions"]
        if item.get("skills"):
            prompt += "\nRead and apply in order: " + ", ".join(
                f"skills/{skill}/SKILL.md" for skill in item["skills"]
            )
        yield (
            f".claude/agents/{name}.md",
            (
                f"---\nname: {name}\ndescription: {description}\ntools: Read, Grep, Glob\n"
                f"---\n<!-- {MARKER} -->\n{prompt}\n"
            ),
        )
        yield (
            f".codex/agents/{name}.toml",
            (
                f'# {MARKER}\nname = "{name}"\ndescription = {json.dumps(description)}\n'
                f'sandbox_mode = "read-only"\ndeveloper_instructions = {json.dumps(prompt)}\n'
            ),
        )
        yield (
            f".kiro/agents/{name}.json",
            json.dumps(
                {
                    "name": name,
                    "description": description,
                    "prompt": f"{MARKER}.\n{prompt}",
                    "tools": ["read"],
                    "allowedTools": [],
                },
                indent=2,
            )
            + "\n",
        )


def legacy_adapters(source):
    """Recognize adapters from before each original role had skill references."""
    roles = {}
    for name in ("business-understanding", "data-understanding", "evaluation-business"):
        if name in source["roles"]:
            roles[name] = dict(source["roles"][name])
            roles[name].pop("skills", None)
    return dict(render({**source, "roles": roles}))


def install(root, source, check=False):
    pending = []
    previous = legacy_adapters(source)
    for relative, content in render(source):
        path = root / relative
        if path.resolve() != path.absolute():
            raise ValueError(f"Unsafe output: {relative}")
        current = path.read_bytes() if path.exists() else None
        if current == content.encode():
            continue
        if check or (
            current is not None
            and (relative not in previous or current != previous[relative].encode())
        ):
            raise ValueError(
                f"Missing or different adapter: {relative}. Review before regenerating."
            )
        pending.append((path, content, current))
    for path, content, current in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        if current is None:
            with path.open("xb") as stream:
                stream.write(content.encode())
        else:
            with path.open("r+b") as stream:
                if stream.read() != current:
                    raise ValueError(f"Adapter changed during generation: {path}")
                stream.seek(0)
                stream.write(content.encode())
                stream.truncate()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    install(
        ROOT,
        json.loads((ROOT / "agents/roles.json").read_text()),
        parser.parse_args().check,
    )
