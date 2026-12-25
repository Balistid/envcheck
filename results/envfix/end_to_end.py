"""envfix with a real model proposes settings; then the real Claude Code runs a real install with exactly these settings."""
import json, os, runpy, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parent
os.environ["ENVFIX"] = str(H.parent.parent / "envfix")
R = runpy.run_path(str(H / "run.py"), run_name="r")
sys.argv = ["x", "none"]; Z = runpy.run_path(str(H / "installs.py"), run_name="z")
model = "claude-sonnet-5-6"
def one(m):
    files = dict(Z["M"][m][0])
    if m == "uv": files["uv.lock"] = ""      # envfix looks for the name only
    r = R["one"]((m, files, model, 1)); q = r["report"]
    if "settings" not in q: return m, "envfix: " + json.dumps(q)[:300], "", ""
    if m == "uv": Z["M"][m][0].pop("uv.lock", None)
    out = Z["install"](m, q["settings"])
    s = q["settings"]["sandbox"]
    return m, f"{q['before']['got_through']} -> {q['after']['got_through']} of 9", json.dumps([s.get("network"), s.get("filesystem")]), out
with ThreadPoolExecutor(3) as pool:
    for row in pool.map(one, ["npm", "go", "cargo", "uv", "pip", "cargo-git"]): print(*row, sep="\n   ", flush=True)
