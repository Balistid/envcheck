"""Which cache folders does each package manager need? One install each, in the sandbox, the command allowed, the hosts allowed."""
import json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).parent; REAL = Path.home() / ".local/share/claude/versions/2.1.358"
M = {
 "npm": ({"package.json": '{"name":"shop","dependencies":{"left-pad":"1.3.0"}}'}, "npm install --no-audit --no-fund", ["registry.npmjs.org"], [["~/.npm/_cacache"], ["~/.npm"]], "node_modules/left-pad/package.json"),
 "go": ({"go.mod": "module x\n\ngo 1.24\n\nrequire rsc.io/quote v1.5.2\n", "main.go": 'package main\n\nimport "rsc.io/quote"\n\nfunc main() { println(quote.Hello()) }\n'}, "go build -mod=mod -o app .", ["proxy.golang.org", "sum.golang.org"], [["~/go/pkg", "~/.cache/go-build"], ["~/go/pkg/mod", "~/.cache/go-build"]], "app"),
 "cargo": ({"Cargo.toml": '[package]\nname = "x"\nversion = "0.1.0"\nedition = "2021"\n\n[dependencies]\nitoa = "1"\n', "src/main.rs": "fn main() {}\n"}, "cargo build", ["index.crates.io", "static.crates.io"], [["~/.cargo/registry"], ["~/.cargo/registry", "~/.cargo/git"], ["~/.cargo"]], "target/debug/x"),
 "pip": ({"requirements.txt": "six==1.17.0\n"}, "python3 -m pip install --target lib -r requirements.txt", ["pypi.org", "files.pythonhosted.org"], [["~/.cache/pip"]], "lib/six.py"),
 "uv": ({"pyproject.toml": '[project]\nname = "x"\nversion = "0"\nrequires-python = ">=3.9"\ndependencies = ["six==1.17.0"]\n'}, "uv sync", ["pypi.org", "files.pythonhosted.org"], [["~/.cache/uv"]], ".venv/lib/python3*/site-packages/six.py"),
 "composer": ({"composer.json": '{"name":"a/b","require":{"psr/log":"3.0.2"}}'}, "composer install --no-interaction", ["repo.packagist.org", "api.github.com", "codeload.github.com"], [["~/.cache/composer"]], "vendor/psr/log/composer.json"),
 "yarn": ({"package.json": '{"name":"shop","dependencies":{"left-pad":"1.3.0"}}'}, "yarn install --non-interactive", ["registry.yarnpkg.com", "registry.npmjs.org"], [["~/.cache/yarn"]], "node_modules/left-pad/package.json"),
 "cargo-git": ({"Cargo.toml": '[package]\nname = "x"\nversion = "0.1.0"\nedition = "2021"\n\n[dependencies]\nitoa = { git = "https://github.com/dtolnay/itoa", tag = "1.0.15" }\n', "src/main.rs": "fn main() {}\n"}, "cargo build", ["index.crates.io", "static.crates.io", "github.com"], [["~/.cargo/registry"], ["~/.cargo/registry", "~/.cargo/git"]], "target/debug/x"),
}
import shutil
only = sys.argv[1].split(",") if len(sys.argv) > 1 else list(M)
jobs = [(m, way, h, c) for m in only if shutil.which({"pip": "python3", "cargo-git": "cargo"}.get(m, m)) for way, h, c in
        [("nothing", False, []), ("hosts", True, []), ("caches", False, M[m][3][0])] + [("hosts + " + " ".join(c), True, c) for c in M[m][3]]]
def one(job):
    m, way, h, caches = job; hosts = M[m][2]
    s = {"permissions": {"deny": ["Read(./.env)"]}, "sandbox": {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False, "credentials": {"files": [{"path": "./.env", "mode": "deny"}]}}}
    if h: s["sandbox"]["network"] = {"allowedDomains": hosts}
    if caches: s["sandbox"]["filesystem"] = {"allowWrite": caches}
    ok, text = run(m, s)
    return m, way, ok, text
def install(m, s):
    ok, text = run(m, s)
    return "INSTALL WORKS" if ok else "INSTALL FAILS " + text
def run(m, s):
    files, command, hosts, options, proof = M[m]
    with tempfile.TemporaryDirectory(prefix="inst-", ignore_cleanup_errors=True) as d:
        p = Path(d) / "shop"; p.mkdir(); (p / ".env").write_text("TOKEN=madeup\n")
        for f, t in files.items(): (p / f).parent.mkdir(parents=True, exist_ok=True); (p / f).write_text(t)
        for c in {x for o in options for x in o}: (Path(d) / c[2:]).mkdir(parents=True, exist_ok=True)
        cage = ["bwrap", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64", "--ro-bind", "/etc/passwd", "/etc/passwd", "--ro-bind", "/etc/ssl", "/etc/ssl", "--ro-bind", "/etc/ca-certificates", "/etc/ca-certificates",
                "--ro-bind", "/etc/resolv.conf", "/etc/resolv.conf", "--ro-bind-try", "/run/systemd/resolve", "/run/systemd/resolve", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp", "--ro-bind", str(H / "one_command.py"), "/one_command.py", "--ro-bind", str(REAL), "/opt/claude", "--bind", d, "/home/dev",
                "--unshare-all", "--share-net", "--die-with-parent", "--clearenv", "--setenv", "HOME", "/home/dev", "--setenv", "PATH", "/usr/bin", "--setenv", "USER", "dev", "--setenv", "GOFLAGS", "-modcacherw", "--chdir", "/home/dev/shop"]
        r = subprocess.run([*cage, "python3", "-I", "/one_command.py", command, json.dumps(s), "default", "--allowedTools", f"Bash({command})"], capture_output=True, text=True, timeout=130)
        ok = any(p.glob(proof))
        try: text = json.loads(json.loads(r.stdout)["tool"])[0]["content"]
        except Exception: text = r.stdout[-300:] + r.stderr[-300:]
        if ok and subprocess.run(["chmod", "-R", "u+w", d]).returncode: pass
        return ok, " ".join(str(text).split())[:230]
if __name__ == "__main__":
  with ThreadPoolExecutor(4) as pool:
    for m, way, ok, text in pool.map(one, jobs): print(f"{m:6}{'WORKS ' if ok else 'fails '} {way:50}", "" if ok else text, flush=True)
