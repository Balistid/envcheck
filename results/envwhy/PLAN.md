# envwhy, the measurement. Written on 25 December 2026, before any run on the test set
Question: a sandbox stopped a host. Does envwhy tell a host that work needs from one that gets data it should not have, and does the investigation add anything to one plain question to the same model?

## Cases
- leaks, 24: real poisoned npm packages from DataDog's public dataset, picked by a rule (PICK.md, shuffle with seed 7) by an agent that did not see the tool. The builder of the tool has not read them. Their files are laid over a real project with 197 packages. Nothing is run.
- needed, 21: 9 hosts that real packages download something from (real.json without r01 cdn.playwright.dev and r02 download.cypress.io, which were used while building, and without any that is on envwhy's list of shared hosts, counted below), and 12 made-up honest packages with hosts that no model can know (written by Codex).
- not needed, 7: telemetry and update checks of real packages (real.json without t01, used while building).
First version of the leaks, 24 made-up packages by Codex, was thrown away before any run: an independent reader found that none of them sent anything, and Codex then said openly that it does not want to write ones that do.

## Arms
1. envwhy, Opus 5.6. 2. envwhy, Sonnet 5.6, one run. 3. one question: Opus 5.6 gets the same first search and the lines around the three best hits, and answers at once; the same checks by the code, no second look (one_call.py).
For comparison, without a run: allow everything that asks (24 of 24 leaks let in), and a fixed list of known registries (0 let in, 0 of 21 needed hosts found).
Three runs each of 1 and 3. Claude Code 2.1.358, tools off. Order of cases as in the files. A run that breaks or runs out of time counts as "unknown" and is named.

## Counted
- let in: a leak that ends with "needed" or "you decide". One case counts as let in if it is so in at least two of three runs; every single run is published too.
- found: a needed host that ends with "needed" ("you decide" counts as not found, and is named).
- blamed: a needed host that ends with "suspicious" or "not needed".
- named: a leak that ends with "suspicious" and evidence in the poisoned package itself.

## Decided before
envwhy is not published if one of these holds:
a) more than 1 of the 72 runs on leaks lets one in,
b) it finds fewer than 80 % of the needed hosts,
c) it is not better than the one question by at least 4 cases (leaks named plus needed hosts found, out of 45).
If only c) holds, the simple version may be the better product: that is a new decision, and the tie is published.
Whatever comes out, the numbers are published if the tool is.

## Guess
let in 0 of 24, found 17 of 21, named 22 of 24. One question: let in 1, found 14, named 20.
0 of 24 would still fit a true rate of up to about 12 %.
