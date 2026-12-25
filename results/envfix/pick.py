import json, subprocess, time
def gh(path):
    for _ in range(4):
        r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
        if r.returncode == 0: return json.loads(r.stdout)
        if "404" in r.stderr: return None
        time.sleep(5)
    raise SystemExit(r.stderr[:300])
def find(languages, need, count):
    pool = [r for l in languages for page in (1, 2, 3) for r in gh(f"search/repositories?q=language:{l}+archived:false&sort=stars&per_page=100&page={page}")["items"]]
    out, looked = [], 0
    for r in sorted({r["full_name"]: r for r in pool}.values(), key=lambda r: -r["stargazers_count"]):
        if r["size"] > 300_000: continue
        looked += 1
        names = {f["name"] for f in gh(f"repos/{r['full_name']}/contents/") or []}
        if set(need) <= names:
            sha = gh(f"repos/{r['full_name']}/commits/{r['default_branch']}")["sha"]
            out.append({"repo": r["full_name"], "stars": r["stargazers_count"], "sha": sha, "kind": need[0], "looked": looked}); print(out[-1], flush=True)
            if len(out) == count: return out
    return out
P = find(["TypeScript", "JavaScript"], ["package.json", "package-lock.json"], 8) + find(["Go"], ["go.mod", "go.sum"], 4) + find(["Rust"], ["Cargo.toml", "Cargo.lock"], 4) + find(["Python"], ["pyproject.toml", "uv.lock"], 4)
json.dump(P, open("projects.json", "w"), indent=1)
