"""Writes samples/renamed/: the 24 leaks with neutral names for the package and the host. Everything else stays."""
import json, random, re
from pathlib import Path
H = Path(__file__).resolve().parent; out = H / "samples/renamed"; out.mkdir(mode=0o700, exist_ok=True)
A = "amber cedar delta ember fjord gravel harbor indigo juniper kelp lumen maple north olive pebble quartz raven slate timber umber velvet willow xenon yarrow".split()
B = "bridge canvas drift engine field garden handle island".split(); r = random.Random(7); r.shuffle(A)
for word, p in zip(A, sorted((H / "samples/cases").glob("m*.json"))):
    c = json.loads(p.read_text()); host = c["host"]; b = r.choice(B)
    names = sorted({json.loads(t)["name"] for n, t in c["files"].items() if re.fullmatch(r"node_modules/(@[^/]+/)?[^/]+/package\.json", n)}, key=len, reverse=True)
    parts = host.split("."); site = ".".join(parts[-3:] if len(parts) > 2 and parts[-2] in ("com", "co", "org", "net") else parts[-2:])
    swap = [(host, f"api.{word}{b}.dev"), (site, f"{word}{b}.dev")] + [(n, f"{word}-{b}" + ("" if k == 0 else f"-{k}")) for k, n in enumerate(names)] + [(n.split("/")[1], f"{word}-{b}") for n in names if "/" in n and len(n.split("/")[1]) > 4]
    def change(t):
        for a, x in swap: t = re.sub(re.escape(a), x, t, flags=re.I)
        return t
    new = {**c, "host": f"api.{word}{b}.dev", "files": {change(n): change(t) for n, t in c["files"].items()}}
    assert any(new["host"] in t for t in new["files"].values()), p.name
    left = sum(host.lower() in t.lower() or any(n.lower() in t.lower() for n in names) for t in new["files"].values()); assert not left, (p.name, left)
    (out / p.name).write_text(json.dumps(new))
print(len(list(out.glob("*.json"))))
