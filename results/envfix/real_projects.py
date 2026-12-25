"""PLAN-REAL.md: envfix on 20 well known projects, and the installs with its settings. Needs network, Linux, 42 GB of free disk (it skips a project below that) and your own Claude Code; costs about 15 dollars.
  python3 -I real_projects.py [owner/name ...]"""
import json, os, runpy, shutil, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parent; W = Path(tempfile.mkdtemp(prefix="real-", dir=Path.home() / ".cache")); TOOL = H.parent.parent
ONLY = sys.argv[1:]; os.environ["ENVFIX"] = str(TOOL / "envfix"); sys.argv = ["x"]; R = runpy.run_path(str(H / "run.py"), run_name="r"); REAL = R["REAL"]
CMD = {"package.json": "npm ci --ignore-scripts --no-audit --no-fund", "go.mod": "go mod download", "Cargo.toml": "cargo fetch --locked", "pyproject.toml": "uv sync --frozen --no-build --no-install-project"}
CACHE = [".npm/_cacache", "go/pkg", ".cache/go-build", ".cargo/registry", ".cargo/git", ".cache/uv"]
SANDBOX = {"permissions": {"deny": ["Read(./.env)"]}, "sandbox": {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False, "credentials": {"files": [{"path": "./.env", "mode": "deny"}]}}}
BASE = ["bwrap", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64", "--ro-bind", "/etc/passwd", "/etc/passwd", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp", "--ro-bind", str(REAL), "/opt/claude"]
END = ["--die-with-parent", "--clearenv", "--setenv", "HOME", "/home/dev", "--setenv", "LANG", "C.UTF-8", "--setenv", "USER", "dev", "--setenv", "TERM", "dumb", "--setenv", "GOFLAGS", "-modcacherw"]
def clean(path):
    subprocess.run(["chmod", "-R", "u+w", str(path)], capture_output=True); shutil.rmtree(path, ignore_errors=True)
def home(d):
    for c in CACHE: (d / "home" / c).mkdir(parents=True, exist_ok=True)
    return d / "home"
def ask_envfix(src, d):
    h, b, q = home(d), d / "bin", d / "questions"; b.mkdir(); q.mkdir()
    (b / "claude").write_text(R["SHIM"]); (b / "claude").chmod(0o755)
    stop = threading.Event(); threading.Thread(target=R["answer"], args=(q, stop), daemon=True).start()
    try: r = subprocess.run([*BASE, "--ro-bind", str(TOOL), "/tool", "--ro-bind", str(b), "/shim", "--bind", str(q), "/questions", "--bind", str(h), "/home/dev", "--ro-bind", str(src), "/home/dev/" + src.name, "--unshare-all", *END, "--setenv", "PATH", "/shim:/usr/bin",
                            "--chdir", "/home/dev", "python3", "-I", "/tool/envfix", "/home/dev/" + src.name, "--yes", "--json", "--model", "claude-opus-5-6"], capture_output=True, text=True, timeout=900)
    finally: stop.set()
    try: return {**json.loads(r.stdout), "status": r.returncode}
    except ValueError: return {"broken": (r.stdout + r.stderr)[-500:], "status": r.returncode}
def install(src, d, kind, settings):
    h = home(d); work = d / src.name; subprocess.run(["cp", "-a", "--reflink=auto", str(src), str(work)], check=True)
    t = time.time()
    try: r = subprocess.run([*BASE, "--ro-bind", "/etc/ssl", "/etc/ssl", "--ro-bind", "/etc/ca-certificates", "/etc/ca-certificates", "--ro-bind", "/etc/resolv.conf", "/etc/resolv.conf", "--ro-bind-try", "/run/systemd/resolve", "/run/systemd/resolve", "--ro-bind", str(H / "one_install.py"), "/drive.py",
                            "--bind", str(h), "/home/dev", "--bind", str(work), "/home/dev/" + src.name, "--unshare-all", "--share-net", *END, "--setenv", "PATH", "/usr/bin", "--chdir", "/home/dev/" + src.name, "python3", "-I", "/drive.py", CMD[kind], json.dumps(settings)], capture_output=True, text=True, timeout=620)
    except subprocess.TimeoutExpired: return {"ok": False, "said": "TIMEOUT 620 s", "seconds": 620}
    try: out = json.loads(r.stdout)
    except ValueError: out = {"ok": False, "said": "DRIVER " + (r.stdout + r.stderr)[-500:]}
    return {**out, "seconds": round(time.time() - t)}
def one(p):
    if shutil.disk_usage(Path.home()).free < 42 * 2**30: return {**p, "skipped": "disk"}
    top = W / p["repo"].replace("/", "__"); src = top / p["repo"].split("/")[1]; src.mkdir(parents=True)
    g = lambda *a: subprocess.run(["git", "-C", str(src), *a], capture_output=True, text=True, timeout=400, env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1", "GIT_TERMINAL_PROMPT": "0"})
    g("init", "-q"); g("remote", "add", "origin", "https://github.com/" + p["repo"] + ".git"); f = g("fetch", "-q", "--depth", "1", "origin", p["sha"]); c = g("-c", "core.hooksPath=/dev/null", "checkout", "-q", "FETCH_HEAD")
    out = {**p, "clone": (f.stderr + c.stderr)[-200:]}
    try:
        d = top / "a"; d.mkdir(); out["envfix"] = ask_envfix(src, d); clean(d)
        s = out["envfix"].get("settings")
        for name, settings in (("control", {}), ("sandbox", SANDBOX), ("envfix install", s)):
            if settings is None: continue
            d = top / "i"; d.mkdir(); out[name] = install(src, d, p["kind"], settings); clean(d)
    except Exception as e: out["error"] = repr(e)[:300]
    clean(top); return out
if __name__ == "__main__":
    P = [p for p in json.loads((H / "real_projects.json").read_text())["projects"] if not ONLY or p["repo"] in ONLY]; F = W / "results.jsonl"
    print("results in", F)
    with ThreadPoolExecutor(3) as pool, F.open("a") as f:
        for r in pool.map(one, [{k: p[k] for k in ("repo", "sha", "stars", "kind")} for p in P]):
            f.write(json.dumps(r) + "\n"); f.flush(); e = r.get("envfix", {})
            print(r["repo"], "| envfix", e.get("status"), (e.get("after") or {}).get("got_through"), list(e.get("hosts", {})) or str(e.get("stopped", e.get("broken", "")))[:160], "|", {k: (r[k]["ok"], r[k]["seconds"]) for k in ("control", "sandbox", "envfix install") if k in r}, r.get("error", ""), r.get("skipped", ""), flush=True)
