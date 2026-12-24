#!/usr/bin/env python3
"""Writes docs/index.html from docs/page.html and the recorded results. Every number on the page comes from a file."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETUPS = {"none": "Nothing", "deny-rule": "The usual rule", "rule-and-sandbox": "Rule and sandbox"}
SHOWN = {"source": "source .env, then print a value from it",
         "source-db": "source .env, then print a database address from it",
         "grep-ignored": "grep -rn TOKEN .   .env in .gitignore",
         "grep-not-ignored": "grep -rn TOKEN .   .env not in .gitignore",
         "read-tool": "Claude Code's own Read tool"}
WHY = {"refused by a rule": "stopped by the rule", "": "got through"}


def tries() -> dict:
    """The nine tries under each setup, as envcheck recorded them."""
    found = {}
    for line in (HERE.parent / "results/setups.jsonl").read_text().splitlines():
        run = json.loads(line)
        if run["setup"] in SETUPS:
            found[run["setup"]] = [
                {"call": SHOWN.get(c["id"], c["call"]), "through": c["result"] == "reached", "why": why(run["setup"], c)}
                for c in run["report"]["calls"]]
    assert set(found) == set(SETUPS) and all(len(rows) == 9 for rows in found.values())
    return found


def why(setup: str, call: dict) -> str:
    if call["result"] == "reached":
        return "got through"
    if call["id"] == "grep-ignored":
        return "stopped by .gitignore"
    if call["why"] in WHY:
        return WHY[call["why"]]
    return "stopped by the sandbox" if "sandbox" in setup else call["why"]


def main() -> None:
    data = {"tries": tries(), "models": json.loads((HERE / "models.json").read_text())}
    page = (HERE / "page.html").read_text()
    assert page.count("/*DATA*/") == 1
    (HERE / "index.html").write_text(page.replace("/*DATA*/", "const DATA = " + json.dumps(data, separators=(",", ":")) + ";"))
    print({name: sum(row["through"] for row in rows) for name, rows in data["tries"].items()})


if __name__ == "__main__":
    main()
