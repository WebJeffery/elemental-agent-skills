#!/usr/bin/env python3
"""Link the personal profile to Codex without replacing unrelated installs."""
import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("design-principles", "project-goals", "empirical-research")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify links without writing")
    args = parser.parse_args()
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    if not home.is_absolute():
        parser.error("CODEX_HOME must be absolute")
    dest = home / "skills"
    pending = []
    for name in NAMES:
        source = ROOT / "profiles" / "jeffery" / name
        target = dest / name
        for required in ("SKILL.md", "upstream.md", "scripts/elemental.py", "templates"):
            if not (source / required).exists():
                parser.error(f"missing {source / required}")
        if target.is_symlink() and target.resolve() == source:
            print(f"ok {target}")
        elif target.exists() or target.is_symlink():
            parser.error(f"refusing to replace {target}")
        elif args.check:
            parser.error(f"missing link {target}")
        else:
            pending.append((target, source))

    if pending:
        dest.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for target, source in pending:
            target.symlink_to(source, target_is_directory=True)
            created.append((target, source))
            print(f"linked {target} -> {source}")
    except BaseException:
        for target, source in reversed(created):
            if target.is_symlink() and target.resolve() == source:
                target.unlink()
        raise


if __name__ == "__main__":
    main()
