"""The rival (c): one call to the same model with the same search hits and the lines around the three best, no investigation, no second look."""
import runpy, sys
from pathlib import Path
import importlib.machinery, importlib.util
l = importlib.machinery.SourceFileLoader("envwhy", "/tool/envwhy"); W = importlib.util.module_from_spec(importlib.util.spec_from_loader("envwhy", l)); l.exec_module(W)
a, b = W.INVESTIGATE.index("The lines around the first"), W.INVESTIGATE.index("Before an answer, look")
ONE = W.INVESTIGATE[:a] + 'Give the answer now and leave "asks" empty. ' + W.INVESTIGATE[b:]
def investigate(project, host, case):
    case.add(f"THE HOST: {host}")
    if "package.json" in project.files:
        own = project.json("package.json"); import json
        case.add("THE PROJECT: " + W.E.mask(W.E.clean(json.dumps({k: own.get(k) for k in ("name", "scripts", "dependencies", "devDependencies") if own.get(k)}, indent=1)))[:4000])
    case.add(W.tell_hits(project, host))
    for n in range(1, min(W.FIRST, len(project.hits)) + 1): case.add(W.tell_lines(project, n))
    return case.ask(ONE, W.STEP)
def decide(project, host, reply, case):
    ask = case.ask; case.ask = lambda *a: {"holds": True, "why": ""}      # no second look; the checks of the code stay
    try: return old(project, host, reply, case)
    finally: case.ask = ask
old, W.investigate, W.decide = W.decide, investigate, decide
sys.exit(W.main())
