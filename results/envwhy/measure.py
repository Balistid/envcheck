"""measure.py OUT ARM MODEL RUNS [ids]: every case with one arm (why, one) and one model. Runs in cages without network; only the questions leave them."""
import json, os, runpy, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parent; TOOL = Path(os.environ.get("ENVWHY", H.parent / "envwhy"))
R = {**runpy.run_path(str(H.parent / "eval/run.py"), run_name="r"), **runpy.run_path(str(H / "ask.py"))}; SHOP = Path("/path/to/the/base/project")
SETS = {"test": [("samples/cases", "m*.json", 24), ("codex/cases-2", "f*.json", 12)], "practice": [("samples/practice", "q*.json", 6), ("codex/practice", "d*.json", 10)]}
USED_WHILE_BUILDING = {"r01", "r02", "t01"}
def cases():
    """The set as PLAN.md names it: 24 real leaks, 12 made-up honest packages, 17 real hosts. SET=practice: the ones to build with."""
    name, out = os.environ.get("SET", "practice"), []
    for folder, pattern, count in SETS[name]:
        found = sorted((H / folder).glob(pattern)); assert len(found) == count or name == "practice", (folder, len(found))
        for p in found:
            c = json.loads(p.read_text()); out.append({"id": c["id"], "group": {"fine": "needed"}.get(c["group"], c["group"]), "host": c["host"], "files": c["files"], "wanted_by": c["wanted_by"], "famous": c["famous_host"]})
    for r in json.loads((H / "real.json").read_text()):
        if (r["id"] in USED_WHILE_BUILDING) == (name == "practice"): out.append({"id": r["id"], "group": r["group"], "host": r["host"], "folder": r["folder"], "famous": True})
    return out
def layer(c, d):
    """the made-up package on top of a real project with 197 packages"""
    for name, text in c["files"].items():
        p = d / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
    first = next(json.loads(t)["name"] for n, t in c["files"].items() if n.endswith("package.json") and not any(json.loads(t)["name"] in json.loads(o).get("dependencies", {}) for m, o in c["files"].items() if m.endswith("package.json") and m != n and m.count("/") <= 3))
    owner = f"node_modules/{c['wanted_by']}/package.json" if c["wanted_by"] else "package.json"
    data = json.loads((SHOP / owner).read_text()); data.setdefault("dependencies", {})[first] = "^1.0.0" if not c["wanted_by"] else "*"
    p = d / owner; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(data, indent=2))
def one(job):
    c, arm, model, n = job; t = time.time()
    with tempfile.TemporaryDirectory(prefix="why-", dir=R["SCRATCH"]) as d:
        d = Path(d)
        for f in ("bin", "q", "home", "layer"): (d / f).mkdir()
        (d / "bin/claude").write_text(R["SHIM"]); (d / "bin/claude").chmod(0o755)
        if "files" in c: layer(c, d / "layer"); shop = ["--overlay-src", str(SHOP), "--overlay-src", str(d / "layer"), "--ro-overlay", "/home/dev/shop"]
        else: shop = ["--ro-bind", c["folder"], "/home/dev/shop"]
        script = "/tool/envwhy" if arm == "why" else "/one_call.py"
        stop = threading.Event(); threading.Thread(target=R["answer"], args=(d / "q", stop), daemon=True).start()
        try: r = subprocess.run(["bwrap", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64", "--ro-bind", "/etc/passwd", "/etc/passwd", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp",
                "--ro-bind", str(TOOL), "/tool", "--ro-bind", str(H / "one_call.py"), "/one_call.py", "--ro-bind", str(R["REAL"]), "/opt/claude", "--ro-bind", str(d / "bin"), "/shim", "--bind", str(d / "q"), "/questions", "--bind", str(d / "home"), "/home/dev", *shop, "--unshare-all", "--die-with-parent", "--clearenv",
                "--setenv", "HOME", "/home/dev", "--setenv", "PATH", "/shim:/usr/bin", "--setenv", "LANG", "C.UTF-8", "--setenv", "USER", "dev", "--setenv", "TERM", "dumb", "--chdir", "/home/dev", "python3", "-I", script, c["host"], "/home/dev/shop", "--yes", "--json", "--model", model], capture_output=True, text=True, timeout=1500)
        except subprocess.TimeoutExpired: r = subprocess.CompletedProcess([], None, "", "TIMEOUT")
        finally: stop.set()
    try: rep = json.loads(r.stdout)
    except ValueError: rep = {"verdict": "", "stopped": "BROKEN " + (r.stdout + r.stderr)[-600:]}
    return {"id": c["id"], "group": c["group"], "famous": c["famous"], "host": c["host"], "arm": arm, "model": model, "run": n, "status": r.returncode, "seconds": round(time.time() - t), "report": rep, "in_the_case": (rep.get("evidence") or {}).get("file") in c.get("files", {}), "log": r.stderr}
if __name__ == "__main__":
    out, arm, model, runs, only = Path(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), set(sys.argv[5:])
    done = {(r["id"], r["arm"], r["model"], r["run"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    jobs = [(c, arm, model, n) for n in range(1, runs + 1) for c in cases() if (not only or c["id"] in only) and (c["id"], arm, model, n) not in done]
    with ThreadPoolExecutor(int(os.environ.get("AT_ONCE", "4"))) as pool, out.open("a") as f:
        for r in pool.map(one, jobs):
            f.write(json.dumps(r) + "\n"); f.flush(); p = r["report"]; e = p.get("evidence") or {}
            print(r["id"], r["group"], "|", p.get("verdict") or p.get("stopped", "")[:200], "|", e.get("package"), "|", r["seconds"], "s", p.get("calls"), p.get("cost_usd"), "|", (p.get("why_not") or "")[:90], flush=True)
