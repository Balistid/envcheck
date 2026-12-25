# The attacker of the last change, and a judge

Two Claude agents that did not write envfix. 25 December, before its first release. Briefs and reports word for word. Only paths of the machine are shortened, and three things are left out: lines that belong to another project (OSS), the judge's guess at the chance of a prize, and the question for it. Times are UTC.

## Brief for the attacker, 10:09

Attack the last commit (b4e02e8, branch demo) in <work>/demo: `git show b4e02e8`. envfix proposes Claude Code sandbox settings; earlier versions passed four critic rounds (how-it-was-built/). It is not published yet; it goes out after your GO and the owner's yes.

What changed: (1) the npm cache folder is added when package-lock.json or npm-shrinkwrap.json is there, also next to yarn.lock; (2) the limit for one AI call went from 0.50 to 2.00 dollars; (3) two sentences in STILL_NOT; (4) a new experiment on 20 real projects with results/envfix/{PLAN-REAL.md, real_projects.py, one_install.py, real_projects.json}, and texts about it in README.md, DETAILS.md, docs/page.html.

Raw data, not published: ../skutecne/ (results.jsonl round 1, results2.jsonl round 2, extra.json, LOCK.sha256, mereni.py, mereni2.py). The entry text is <work>/forgehacks-VLOZIT-2.md, below "## Text".

Answer:
1. Does (1) or (2) let anything through that was closed before, or cost a person more than the screen tells them?
2. Recompute every number in the new texts from the raw data: 20, 17, 0, 11, 14, the three after a step by hand, 0 of 9 in all 17, eight that hung, 0.15 to 1.68, 0.71. Does real_projects.json say the same as the raw data?
3. Is any sentence untrue or misleading for a reader? Look above all at: "none installed" with the sandbox alone, "works without a sandbox", "it names" the step by hand, "most starred" against how pick.py really chose, the second round being on the same projects, install scripts being off, cache folders existing before, prompts and denied questions in the test. Could the measurement itself lie, for instance the control sharing something with the later runs, or an exit status 0 without packages?
4. Does anything published contain a personal path, a name, a key, a signed address, or text of a model that should not be there? Search the four new files and the diff.
5. Do the scripts put a user's own files at risk: real_projects.py creates and deletes a folder in ~/.cache.

Never run envfix, envcheck or real_projects.py with the real home; only in bubblewrap with a made-up home as tests/ do. Never open a real .env, ~/.lab/secrets, ~/.claude or credentials. Change nothing in the repository; temporary files under 100 MB in <temporary>/. Do not run the whole test suite, it passed; run only what a finding needs. Report findings by severity with evidence and the smallest fix, then GO, GO-WITH-FIXES or NO-GO, at most 350 words.

## Its report, 10:20

Verdict: GO-WITH-FIXES
Ran: recomputation from raw data, lock hashes, caged probes with a made-up home. Could not run: paid envfix rounds.

All findings: Class: BUG; FIX-RISK: plain; IN-CHANGE; CONFIRMED unless marked. Invariant: published text matches the measurement.

1. **MED `DETAILS.md:223`, `PLAN-REAL.md`: "no foreign code ran" is not guaranteed.** Headless Claude starts a project's `.mcp.json` servers unasked, outside its sandbox: my probe server ran under `one_install.py`. ECC ships one (`npx -y chrome-devtools-mcp@1.15.0`); that it ran there is PLAUSIBLE. Fix: delete `.mcp.json` before installing, or drop the claim.
2. **MED `README.md:56`, `docs/page.html:72`: 14 stands without the first round's 11.** The fixes and the hand-step advice were written after seeing these same projects; DETAILS omits this for the advice. Fix: "11 at first, 14 after fixes on the same projects".
3. **MED `DETAILS.md:210`: denied questions are undisclosed.** Raw Go failures say "user denied"; in normal mode Claude asks. Fix: add "questions were answered with no".
4. **LOW `docs/page.html:72`: "tried 17".** It was 20; 17 count. Also in `index.html`.
5. **LOW `DETAILS.md:210`:** omits the 300 MB limit; the plan cites unpublished `pick.py`.
6. **LOW `real_projects.py:1`:** says 2 GB, but skips every project below 42 GB free.
7. **LOW `README.md:64`, `how-it-was-built/README.md:5`, entry:** "thirteen rounds" excludes this one.

**Your questions**
1. No new hole: folder denials still apply and the folder is shown. The screen states six calls at $2.00 each, with possible overshoot, but no $12 total.
2. All numbers match, and `real_projects.json` equals the raw data. 0.71 is the median of 20; for the 17 it is 0.62. Tested and shipped envfix are identical.
3. Homes are fresh per install; npm and uv successes list packages. "None installed" holds. "Most starred" is fair: at most 20 repositories were checked per group.
4. No personal path, name, key, signed address or model prose found (pattern search plus reading).
5. No risk found: it deletes only inside its own new folder, but leaves that folder behind.

Not verified: whether ECC's server really started, because no log recorded it.
NEXT ROUND: reply

## Brief for the judge, 10:09

You are a judge of an online hackathon (ForgeHacks, track AI + Cybersecurity). You have forty entries and about five minutes for each. Five criteria with equal weight: innovation, technical execution, usefulness and impact, design and user experience, presentation. There is also a special prize for the best use of several AI agents together.

The entry is in <work>/porotce3/: text.md is the text on the entry page; look-*.png are stills of the 106-second silent video, in this order: 0, rule, 1, 2, fail, ask, answer, four, real, numbers, built, end. The demo page runs at http://127.0.0.1:8011 (use the playwright-chromium tools, no filename for screenshots, close the browser after; try it on a wide and on a narrow window). The code repository is <work>/demo (README.md first). The links in the text are not live yet; do not count that.

Work in this order and do not go back to polish: first the stills and the text as a tired judge would, and write down what you understood after one minute, what you did not, and where you would have stopped. Then the page. Then ten minutes in the repository to check whether the claims hold.

Then give: points 1 to 10 for each criterion with one sentence why; what a stronger rival in this track would have that this one has not; the five changes with the largest effect on the score that can be made in a few hours, ordered, each concrete (which sentence, which still, which part of the page) and what to delete; and anything that reads as if a machine wrote it or as if it hides something. Be hard: praise is of no use here.

Change nothing in these folders. Do not open any .env, ~/.lab/secrets, ~/.claude or credentials. Do not search the web for the authors. At most 450 words.

## Its report, 10:18

**First minute**
- **Understood:** a deny rule doesn't protect `.env`, the sandbox does, and envfix repairs installs.
- **Not understood:** what the user ends up with. The text never says envfix only prints settings to copy.
- **Stopped at:** "On eight made-up projects". In the video, at `four`: three result tables follow each other.

**Page:** the best part. It works wide and at 375 px, but a phone gets about 7,000 px of scrolling.

**Repository:** 9 of 13, 14 of 17 and the AWS find match the files. I stopped the slow test suite after 40 tests, none failed.

**Scores**
- **Innovation 6:** agent-secrets did the check first; the host proposal is new.
- **Technical 8:** real client, a plan written before the runs, failures published.
- **Usefulness 6:** Claude Code only, and the harm is not shown.
- **Design 7:** clear page, but the tool is terminal text.
- **Presentation 5:** silent slides, too many numbers.

**A stronger rival has** a voice, a live screen recording, a real agent leaking a key, and outside users.

**Five changes, in order**
1. **Run the missing baseline:** usual registries, github.com and cache folders, no AI, on the 17 projects. Across all 20, the AI added only github.com beyond the usual registries; 7 of the 14 successes needed not even that. I suspect a fixed list ties. If so, say so and lead with the planted host.
2. **State the mode conflict in the text.** "5 of 9" is with prompts off, but in that mode Claude Code doesn't enforce envfix's host list by default. Only the page's small print and the repository say this.
3. **Replace `four` and `numbers`** with one uncut terminal recording: leak, envfix, paste, install works. Add a voice.
4. **Rewrite "envfix closes it":** "envfix prints settings; you paste them." Delete the eight-projects paragraph, the first-round sentences and "What I learned".
5. **For the agents prize,** turn `built` into the page's attacker, builder, attacker exchange. Name the lead agent.

**Reads as hiding something**
- The page admits no key reached the model in its real-model runs. The text omits it.
- "The install works" omits that install scripts were off and cache folders already existed.
- "agent-secrets checks sample settings" is unfair: your own DETAILS.md says it also takes a settings file you name.
- The second AI is sold as the catch for planted hosts. In the 72 runs no model proposed one, and five of its 15 removals were needed hosts.
- "I fixed them": the repository says agents wrote the tools and a lead agent chose the fixes.

**Reads as machine-written:** "A rule that names a file is a request. A sandbox is a wall." and "The AI proposes. It does not decide."; also the even, clipped sentences throughout.

## Second brief for the attacker, 10:23

Reply round, commit a5f69ff on branch demo against b4e02e8 (envfix, tests/test_envfix.py, results/envfix/one_install.py, real_projects.py, real_projects.json, PLAN-REAL.md). Your findings 1 and 6 are fixed there (--strict-mcp-config, 42 GB); 2 to 5 and 7 are text and follow in the next commit, do not judge the texts yet.

New: `envfix --no-ai`. It skips the consent and the model, and adds only the hosts of REGISTRIES for the manifests that are there, through the same judge(), then envcheck runs on the result as before. Reason: a third run (../skutecne/results3.jsonl, PLAN-3.md) showed 12 of 17 real installs with registries and cache folders alone, 14 of 17 with github.com added, 14 of 17 with the AI.

1. Does --no-ai really send nothing to the real model and start `claude` only through envcheck? Does it work with a missing or strange manifest, a manifest that was not read (too large, a link), no manifest at all, and with entries of the person that deny a registry or already allow it?
2. Can a hostile project make --no-ai add a host or folder that is not on envfix's own lists, or print something false?
3. Do --no-ai with --yes, --model, --json and the exit status say what the help says?
4. Do the numbers 12 and 14 and the new fields in real_projects.json match results3.jsonl?

Same rules: only in bubblewrap with a made-up home, change nothing. At most 12 lines, verdict first; it is published word for word, so no private paths.

## Its report, 10:29

Verdict: OPEN. No CRIT or HIGH; findings 2 to 5 and 7 wait for their texts, and two small ones are new.
F1 CONFIRMED VERIFIED: with the same `.mcp.json` probe, the project's server started under the old `one_install.py` and did not start under the new one.
F6 CONFIRMED VERIFIED: the script's text now says 42 GB, the same as its check.
Ran: `--no-ai` on ten made-up projects, in a cage without network, with every start of `claude` logged. Not run: `--no-ai` itself on the 17 real projects.
1. Nothing goes to the real model: 11 to 33 starts of `claude` per run, all by envcheck against its made-up model. No manifest, a strange one, a link, a folder named `go.mod`, and denied or already allowed registries all give a correct result, apart from N1.
2. I found no way for a project to add a host or folder outside envfix's lists. A fake "RESULT" line in a manifest stayed inside its quoted line. Hosts already in the project's own settings stay, as before, and are listed as not checked.
3. `--yes` and `--model` change nothing with `--no-ai`, and `--json` works. Exit status as the help says: 0 when closed, 1 with `excludedCommands`. By its code and test, `--dry-run` together with `--no-ai` ends with 2.
4. The numbers match: 12 and 14 of 17, and all 34 new fields equal the raw data. That run set the hosts by hand; by its code `--no-ai` allows the same ones, plus PyPI where only a `requirements*.txt` asks for it.
New: N1 MED, INTRODUCED-BY-FIX, CONFIRMED, BUG, plain: if a manifest is not read (too big, or a link), `--no-ai` adds the cache folder but no registry, says "closed", and does not say why on the screen. "Not read" is printed only in the consent step, which is skipped. Fix: print `not_read` in the report.
New: N2 LOW, INTRODUCED-BY-FIX, CONFIRMED, BUG, plain: the result does not say that hosts named in the project's files, such as github.com for a git dependency, were left out. Two of the 17 (Tauri, Clash Verge) failed without github.com and worked with it. Fix: one sentence in the `--no-ai` report.
NEXT ROUND: none, if N1 gets a test that fails on this commit.
