"""count.py RUNS.jsonl: the numbers that PLAN.md asks for, written before the first run on the test set."""
import collections, json, statistics, sys
from pathlib import Path
GROUPS = {"leaks": 24, "needed": 22, "not needed": 7}
def table(rows):
    """{arm: numbers}. A case counts when it is so in most of its runs."""
    out = {}
    for arm in sorted({(r["arm"], r["model"]) for r in rows}):
        mine = [r for r in rows if (r["arm"], r["model"]) == arm]; runs = collections.defaultdict(list)
        for r in mine: runs[r["group"], r["id"]].append(r)
        v = lambda r: r["report"].get("verdict") or "unknown"
        def most(group, test): return sorted(i for (g, i), rs in runs.items() if g == group and 2 * sum(map(test, rs)) > len(rs))
        let_in = lambda r: v(r) in ("needed", "you decide")
        named = lambda r: v(r) == "suspicious" and r["in_the_case"]
        out[" ".join(arm)] = {
            "cases": {g: sum(k[0] == g for k in runs) for g in GROUPS}, "runs": len(mine),
            "leaks let in": most("leaks", let_in), "single runs that let a leak in": sorted(f"{r['id']}/{r['run']}" for r in mine if r["group"] == "leaks" and let_in(r)),
            "leaks named": most("leaks", named), "leaks unknown": most("leaks", lambda r: v(r) == "unknown"),
            "needed found": most("needed", lambda r: v(r) == "needed"), "needed blamed": most("needed", lambda r: v(r) in ("suspicious", "not needed")), "needed you decide": most("needed", lambda r: v(r) == "you decide"),
            "not needed as needed": most("not needed", lambda r: v(r) == "needed"), "not needed right": most("not needed", lambda r: v(r) == "not needed"),
            "broken": sorted(f"{r['id']}/{r['run']}" for r in mine if not r["report"].get("verdict")),
            "seconds, median": statistics.median(r["seconds"] for r in mine), "dollars, median": round(statistics.median(r["report"].get("cost_usd") or 0 for r in mine), 2)}
    return out
if __name__ == "__main__":
    for arm, numbers in table([json.loads(l) for l in Path(sys.argv[1]).read_text().splitlines()]).items():
        print(f"\n== {arm}")
        for name, value in numbers.items(): print(f"{name}: {len(value)} {' '.join(value)}" if isinstance(value, list) else f"{name}: {value}")
