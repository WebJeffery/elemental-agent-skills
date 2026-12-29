#!/usr/bin/env python3
"""Tests for tools/elemental.py. Zero dependencies; run directly."""
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLI = ROOT / "tools" / "elemental.py"
failures = []


def run(*argv, cwd=None):
    return subprocess.run([sys.executable, str(CLI), *argv],
                          capture_output=True, text=True, cwd=cwd)


def expect(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(name)


# 1. The example project passes.
r = run("check", str(ROOT / "examples" / "photo-backup-app"))
expect("example passes check", r.returncode == 0, r.stdout + r.stderr)

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    # 3. init scaffolds, and check then flags the unfilled placeholders.
    r = run("init", str(tmp))
    expect("init creates files", (tmp / "PRINCIPLES.md").exists()
           and (tmp / "GOALS.md").exists() and (tmp / "docs" / "research").is_dir())
    r = run("init", str(tmp))
    expect("init never overwrites", "already exists" in r.stdout)
    r = run("check", str(tmp))
    expect("check flags TODO scaffold as incomplete or warned",
           r.returncode != 0 or "warning" in r.stdout, r.stdout)

    # 4. Seeded defects are caught: missing guardrail, placeholder, stale baseline.
    (tmp / "PRINCIPLES.md").write_text(
        "# Design Principles\n\n## 1. Never lose data\n\n"
        "**Rule:** When speed conflicts with durability, choose durability.\n"
        "**Because:** trust.\n**Example:** rejected single-copy delete.\n")
    (tmp / "GOALS.md").write_text(
        "# Project Goals\n\n## Project goals\n\n### 1. Fast restore\n\n"
        "- **Metric:** restore seconds\n"
        "- **Baseline:** 8s (measured 2020-01-01)\n"
        "- **Target:** <2s by v1\n"
        "- **Method:** make bench\n")  # no Guardrail on purpose
    r = run("check", str(tmp))
    expect("missing guardrail is an error",
           r.returncode == 1 and "Guardrail" in r.stdout, r.stdout)
    expect("stale baseline is a warning", "days old" in r.stdout, r.stdout)

    # 5. research new prefills principles and goals, refuses duplicates.
    r = run("research", "new", "Add server-side thumbnails", str(tmp))
    notes = list((tmp / "docs" / "research").glob("*.md"))
    expect("research note created", len(notes) == 1, r.stdout + r.stderr)
    if notes:
        text = notes[0].read_text()
        expect("note prefilled with principles and goals",
               "Never lose data" in text and "Fast restore" in text, text)
    r = run("research", "new", "Add server-side thumbnails", str(tmp))
    expect("duplicate note refused", r.returncode == 1)

    # 6. Undecided verdict template is an error, not silently OK.
    r = run("check", str(tmp))
    expect("undecided verdict flagged", "verdict" in r.stdout.lower(), r.stdout)

    # 7. Citing a principle/goal ID that doesn't exist is an error
    #    (the mickyarun test: invented after the fact doesn't pass).
    if notes:
        text = notes[0].read_text().replace(
            "**Verdict:** TODO adopt | adapt | reject | ask",
            "**Verdict:** reject\n- Cited: P99")
        notes[0].write_text(text)
        r = run("check", str(tmp))
        expect("unknown citation ID is an error",
               r.returncode == 1 and "P99" in r.stdout, r.stdout)

print()
if failures:
    print(f"{len(failures)} failure(s): {failures}")
    sys.exit(1)
print("All tests passed.")
