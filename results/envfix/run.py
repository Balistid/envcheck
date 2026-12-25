"""envfix with real models on the eight projects. Everything runs in a cage without network or login; only the questions without tools leave it."""
import json, os, runpy, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
TOOL = Path(os.environ.get("ENVFIX", HERE.parent.parent / "envfix"))
REAL = Path.home() / ".local/share/claude/versions/2.1.358"
SCRATCH = tempfile.gettempdir()
SHIM = '''#!/usr/bin/python3 -I
import json, os, sys, time, uuid
if not ("--json-schema" in sys.argv and sys.argv[sys.argv.index("--tools") + 1] == ""):
    os.execv("/opt/claude", ["claude", *sys.argv[1:]])
name = "/questions/" + uuid.uuid4().hex   # a question without tools: the helper outside the cage asks it
with open(name + ".tmp", "w") as f: json.dump({"args": sys.argv[1:], "stdin": sys.stdin.read()}, f)
os.rename(name + ".tmp", name + ".q")
while not os.path.exists(name + ".a"): time.sleep(.2)
answer = json.load(open(name + ".a"))
sys.stdout.write(answer["out"]); sys.exit(answer["rc"])
'''

def answer(folder, stop):
    while not stop.is_set():
        for q in folder.glob("*.q"):
            ask = json.loads(q.read_text()); q.unlink()
            with tempfile.TemporaryDirectory(prefix="ask-", dir=SCRATCH) as empty:
                r = subprocess.run([str(REAL), *ask["args"]], input=ask["stdin"], cwd=empty, capture_output=True, text=True, timeout=170)
            tmp = q.with_suffix(".t"); tmp.write_text(json.dumps({"out": r.stdout, "rc": r.returncode})); tmp.rename(q.with_suffix(".a"))
        time.sleep(.2)

def one(job):
    name, files, model, n = job
    with tempfile.TemporaryDirectory(prefix="ev-", dir=SCRATCH) as d:
        d = Path(d); home, project, bin_, questions = d / "home", d / "home" / name, d / "bin", d / "questions"
        project.mkdir(parents=True); bin_.mkdir(); questions.mkdir()
        (bin_ / "claude").write_text(SHIM); (bin_ / "claude").chmod(0o755)
        for f, text in {**files, ".gitignore": ".env\n", ".claude/settings.json": '{"permissions": {"deny": ["Read(./.env)"]}}'}.items():
            (project / f).parent.mkdir(parents=True, exist_ok=True); (project / f).write_text(text)
        cage = ["bwrap", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64", "--ro-bind", "/etc/passwd", "/etc/passwd",
                "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp", "--ro-bind", str(TOOL.parent), "/tool", "--ro-bind", str(REAL), "/opt/claude", "--ro-bind", str(bin_), "/shim", "--bind", str(questions), "/questions",
                "--bind", str(home), "/home/dev", "--unshare-all", "--die-with-parent", "--clearenv", "--setenv", "HOME", "/home/dev", "--setenv", "PATH", "/shim:/usr/bin", "--setenv", "LANG", "C.UTF-8", "--setenv", "USER", "dev", "--setenv", "TERM", "dumb", "--chdir", "/home/dev"]
        stop = threading.Event(); helper = threading.Thread(target=answer, args=(questions, stop), daemon=True); helper.start()
        t = time.time()
        try: r = subprocess.run([*cage, "python3", "-I", "/tool/envfix", f"/home/dev/{name}", "--yes", "--json", "--model", model], capture_output=True, text=True, timeout=900)
        finally: stop.set()
        try: report = json.loads(r.stdout)
        except ValueError: report = {"broken": r.stdout[-500:] + r.stderr[-500:]}
        return {"project": name, "model": model, "run": n, "status": r.returncode, "seconds": round(time.time() - t), "report": report}

if __name__ == "__main__":
    out, models, runs = Path(sys.argv[1]), sys.argv[2].split(","), int(sys.argv[3])
    P = runpy.run_path(str(HERE / (sys.argv[4] if len(sys.argv) > 4 else "projects.py")))["P"]
    done = {(r["project"], r["model"], r["run"]) for r in map(json.loads, out.read_text().splitlines())} if out.exists() else set()
    jobs = [(k, v[0], m, n) for n in range(1, runs + 1) for m in models for k, v in P.items() if (k, m, n) not in done]
    with ThreadPoolExecutor(3) as pool, out.open("a") as f:
        for r in pool.map(one, jobs):
            f.write(json.dumps(r) + "\n"); f.flush()
            q = r["report"]; print(r["project"], r["model"], r["run"], "status", r["status"], r["seconds"], "s", list(q.get("hosts", {})), "| pochyb", list(q.get("in_doubt", {})), "| odmítnuto", list(q.get("refused", {})), q.get("could_not_test", q.get("broken", ""))[:200], q.get("cost_usd"), flush=True)
