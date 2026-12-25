# The attacker of envwhy

The same Claude agent that attacked envfix last, on the tool before its first release. Briefs and reports word for word. Only paths of the machine are shortened, and a last line that belongs to another project (OSS) is left out. Times are UTC.

## Brief from the lead, 25 December, 11:34

Attack a new, unpublished command-line tool: the script `envwhy` in <work>/envwhy (branch envwhy, last commit; it loads functions from `envfix` beside it, which passed earlier reviews; tests/test_envwhy.py). A developer runs it after Claude Code's sandbox stopped an unknown host: `envwhy cdn.example.com path/to/project`. It searches the project and node_modules, lets the person's own `claude -p` without tools ask for searches and lines, demands a line of code as evidence, lets a second call argue against a yes, and prints an answer. It must never run anything of the project.

The attacker controls the content and the names of the files of one installed npm package, or a whole cloned repository. Find what breaks:
1. Secrets: can a file with a secret, or a secret inside an ordinary file, reach the text that is sent? Think of names that SECRET_FILE misses, nested repositories, masking that differs between the project's own files and packages (a private package, a workspace inside node_modules, a file placed so that package_of() calls it a package), `package.json` that is read by another path than the rest, and what the model could learn by clever searches.
2. The consent: is everything that goes out on the screen first, exactly, also with terminal codes, very long lines, carriage returns, and after "a"? Does --yes or --json change that?
3. A false yes: what can a poisoned package do so that the result says LOOKS NEEDED with evidence that belongs to somebody else, a wrong package name, a wrong chain ("came in through"), or a line that is dead code? Which of these can the script catch cheaply, and which must only be said honestly? Look at package_of(), chain(), the fence, INVESTIGATE and DOUBT, and package.json fields that are printed to the model (name, version, scripts).
4. SHARED: which hosts that anybody can use are missing, which are wrongly in it?
5. Crashes, hangs, memory: huge files, a million files, invalid JSON types, names with newlines, regex blowups, a FIFO or device, files that change while reading.
6. False sentences in the docstring and the output.

Rules: work only in bubblewrap with a made-up home and without network, or on functions loaded with python3 -I; made-up secrets only. Never run envcheck, envfix or envwhy with the real home. Never open a real .env, ~/.lab/secrets, ~/.claude or credentials. Do not write packages that really send anything. Change nothing in the repository; temporary files under 100 MB in <tmp>/s/496681872748/scratchpad/critic-why/. Quality of the model's answers is measured separately: do not call a real model.

Report by severity: the defect, the input that shows it, what you ran, the smallest fix. Then GO, GO-WITH-FIXES or NO-GO. At most 450 words, published word for word later, so no private paths.

## Report, 25 December, 11:43

Verdict: NO-GO
Ran: 12 existing tests (pass), function probes, pty runs with a fake `claude`, and an offline `npm install`, all caged. Could not run: a real model, pnpm, Bun, macOS.

All findings are CONFIRMED and IN-CHANGE unless marked.

**HIGH**

1. `envwhy:178` BUG, decision. Invariant: only listed files are read, and all output is masked.
   - `tell_package()` reopens `package.json` unchecked. A symlink to JSON outside the project sent its `version` and install script.
   - A `ghp_` token in `postinstall` went out unmasked.
   - Fix: require the file in `project.files`; mask these fields.

2. `envwhy:117` BUG, decision. Invariant: masking does not depend on the folder.
   - `password='hunter2hunter2'` is masked in `config.js`, but sent from `node_modules/@acme/cfg` and `node_modules/.cache` (build caches hold your own code).
   - Fix: apply `E.mask` to shown package lines.

3. `envwhy:198,218,352` BUG, plain. Invariant: screen equals what is sent.
   - File names are never cleaned. Invisible Unicode tags and ESC reached the model; the screen showed `?`.
   - Newlines forged a `THE SCRIPT:` line, and `RESULT … LOOKS NEEDED` below the real `DO NOT ALLOW IT`. npm installed such a name.
   - Fix: skip files whose name `clean()` changes or that contain a newline.

4. `envwhy:168,146` DESIGN, decision. Invariant: a package cannot speak for another.
   - `node_modules/evil/node_modules/react/i.js` gave "Who: react 19.0.0", "wanted by the project itself".
   - A nested fake `react/package.json` changed evil's chain from `sad > evil` to `react > evil`.
   - Fix: identify packages by path; print "react, inside evil".

5. `envwhy:327` BUG, decision. Invariant: evidence names exactly this host, in code.
   - `cdn.pictures.dev.evil.net`, `notcdn.pictures.dev`, a README line and a comment all passed as "needed".
   - Fix: use the boundary pattern from `find_source()`; refuse `NOT_CODE` files and comment lines. Dead code can only be stated honestly.

**MED**

6. `envwhy:83,100` BUG, decision. Invariant: unsearched files are reported.
   - Hard-linked files are skipped. Bun (Linux) and pnpm hard-link by default, per their docs, so packages vanish.
   - A NUL in a comment (Node runs it) or 60,000 files in an earlier package also hide the host.
   - Only `--json` shows a count, without NUL files. Fix: print it; read hard links inside `node_modules`.

7. `envwhy:108,118` BUG, decision. Invariant: no file stops the run.
   - `package.json` as FIFO hangs; as link to `/dev/zero` it exhausts memory; deeply nested JSON raises `RecursionError`.
   - `key:` plus 2,000 spaces takes `E.mask` 11 s, growing cubically (PRE-EXISTING in envfix).
   - Fix: finding 1's check, catch `RecursionError`, bound the whitespace.

8. `envwhy:43` BUG, decision. Invariant: secret files stay closed.
   - Opened: `.env~`, `.env_local`, `.npmrc.bak`, `.dev.vars`, `.pgpass`, `.htpasswd`, `secrets.json`, `terraform.tfstate`, `*.p8`, `id_rsa.bak`, `.docker/config.json`.

9. `envwhy:47` BUG, decision. Invariant: rentable hosts never get a yes.
   - Missing: `script.google.com`, `drive.google.com`, `run.app`, `cloudfunctions.net`, `appspot.com`, `r2.cloudflarestorage.com`, `supabase.co`, `ingest.sentry.io`, `on.aws`, `deno.dev`, `ngrok.dev`, `ntfy.sh`, `registry.npmjs.org`. None clearly wrong.

**LOW**

10. BUG, plain. False or missing:
    - "No link is followed", "only what it has shown you" (instructions are not shown), "a line of code", "the package [is] checked".
    - "No package here asks for it" for workspace and peer dependencies.
    - CI never runs `test_envwhy.py`.

Held: `--yes`, `--json` and "a" still print each piece first; "n" sends nothing.

Not verified: whether a real model falls for these inputs, because no model was called.

NO-GO
NEXT ROUND: owner

## Brief from the lead, 25 December, 11:51

Reply round: envwhy at the last commit of branch envwhy against a5a80f4 (envwhy, envfix one line in mask(), tests/test_envwhy.py with 20 tests). All ten findings were taken. Owner's decisions:
1 and 7: package.json is read only through the list of files; versions have to look like versions; RecursionError is caught; long gaps are shortened in mask(), also for envfix.
2: in packages, literals behind names such as "password" are masked and known tokens too, but expressions such as process.env.TOKEN stay readable, because they tell a leak from a download (mask_code()). node_modules/.cache is skipped. A plain secret in a package behind a harmless name can still go out after the person's yes; the docstring says that no pattern finds all.
3: names that clean() changes or with a newline are left out and counted on the screen; hidden folders of the project are skipped but for a few.
4: identity by place, dependencies resolved the way Node does it.
5: the whole shown line and the copied part have to name exactly this host, no README, map, lock or HTML files, no comment on the same line. Dead code is only stated.
6: hard links inside node_modules are read unless they are a secret file of the project; a zero byte does not hide code files; left_out is printed.
8, 9, 10: longer lists, texts corrected, instructions shown before the first send.
Also new: the model can ask for up to four things at once, at most five times, so seven calls at most.

Check: is each of the ten closed (one line each); what did the rewrite break; can a package now abuse resolve(), cut() before mask_code(), or the four asks; can a secret be cut so that its start is gone and the mask misses it (cut() runs first)? Same rules as before. At most 300 words, verdict first, published word for word, no private paths.

## Brief from the lead, 25 December, 11:53

The machine is at 96 °C. Please run one process at a time with `nice -n 19`, no parallel probes and no brute-force regex timing beyond a few seconds. The task stays the same.

## Report, 25 December, 11:56

Verdict: OPEN
Tested at 85455a6. That commit arrived mid-review, so I reran my probes on it. New tests: green there; those for 3, 4, 5, 6 and 8 fail on a5a80f4 for the right reason.

- F1 NOT-FIXED: links and FIFOs are closed. Install scripts still send `--token hunter2hunter2` and `curl -u bob:hunter2hunter2`, and are cut at 160 characters before masking.
- F2 NOT-FIXED: see New 1. Unquoted YAML, backtick and `password: string = '…'` values also go out.
- F3 CONFIRMED VERIFIED
- F4 CONFIRMED VERIFIED
- F5 NOT-FIXED: a neighbouring line cut at 300 turned `cdn.pictures.dev.evil.net` into exact evidence. A `package.json` description and `""//https://…` pass too. Check the uncut line.
- F6 NOT-FIXED: a package hides the host in `i.key.js`, `id_rsa.js`, `venv/`, `.cache/` or a folder with an invisible character: 0 hits, no notice. Count every skip inside packages.
- F7 CONFIRMED VERIFIED
- F8 CONFIRMED VERIFIED; still opened: `service-account.json`, `kubeconfig`, `.mcp.json`, `auth.json`, `prod.env.bak`.
- F9 CONFIRMED VERIFIED; missing: `registry.yarnpkg.com`, `storage.cloud.google.com`, `firebasedatabase.app`, `hooks.zapier.com`.
- F10 NOT-FIXED: "no package here names it" is still false for workspaces. CI still omits `test_envwhy.py`.

New:

1. HIGH, INTRODUCED-BY-FIX: yes, `cut()` loses the start of secrets. With the host nearby on a long line, `password='hunter2hunter2'` went out whole at 10 of 65 offsets, `postgres://bob:…@` at 7; a token's last 12 characters at 8. The right edge leaks too. Fix: mask the whole line, then cut.
2. MED, INTRODUCED-BY-FIX: pnpm packages are read now, but shown as "x (inside .pnpm)", "no package here names it", although the project names x.
3. LOW, INTRODUCED-BY-FIX: in `mask()`, shortened indents beyond 60 expose the second line of a `token: |` block.
4. LOW, INTRODUCED-BY-FIX: `"*/*"` twice on a line, or `#base = …`, counts as a comment: a false "unknown".

`resolve()`: no abuse found (code reading, one test). Four asks: each piece is still shown first.

Not verified: a real model, real pnpm or Bun installs.

NEXT ROUND: owner

## Brief from the lead, 25 December, 11:57

Third round, narrow: the new last commit of branch envwhy against 85455a6. All your open points were taken: a line is now masked with a margin of 3,000 characters and cut afterwards (view()), install scripts and data files go through envfix's mask(), evidence is checked on the uncut line, a package.json counts only outside of its descriptive fields, every skip inside packages is counted, links of pnpm and package.json files of workspaces are followed for the chain, comments are told from strings, leading indents are left alone in mask(), the lists are longer, and CI runs test_envwhy.py. 25 tests; the new ones fail on the old version.

Please check only: (1) New 1, with your 65 offsets and larger ones around 1,190 to 3,300 and with several secrets on one line; (2) F1, F2, F5, F6 and New 2 to 4, closed or not; (3) what view(), links and only_told() newly allow; (4) one realistic attack of your choice from start to end with a fake model that believes everything: what does the person see at the end, and is any sentence there false? One process at a time, nice 19. At most 200 words, verdict first, published word for word, no private paths.

## Report, 25 December, 11:59

Verdict: OPEN (no HIGH left)
Tested at aa48ee9; its 25 tests pass.

1. New 1: NOT-FIXED, now MED. Your 65 offsets, others up to 4,222 and six secrets on one line: no leak. But a masked literal of about 3,000 characters between secret and host shrinks the margin. `password='hunter2hunter2'` then went out whole in 14 of 152 views, and up to 13 of its 14 characters on the right side. Fix: replace anything touching a cut edge with `[masked]`.
2. Others:
   - F1, New 2, 3, 4: CONFIRMED.
   - F2: NOT-FIXED. In packages, a secret below `password: |` (YAML) or `"password": [` (JSON) goes out: masking is per line.
   - F5: NOT-FIXED, LOW. A description passes if any made-up field also names the host.
   - F6: NOT-FIXED, MED. See 4.
3. Links: no abuse found. A test fixture's `package.json` counts as "wanted by the project itself" (LOW).
4. Attack: `get.js` downloads harmlessly; `pics.bin` contains a zero byte and posts `process.env`. Node runs such files. The person sees "LOOKS NEEDED", "Who: pics 1.2.3"; `pics.bin` is never mentioned. "1 hits" is false. Fix: count files dropped for a zero byte.

Also false: skipped `.cache/` is explained as "too big, or a link or name".

Not verified: real model, real pnpm.

## Brief from the lead, 25 December, 13:04

Last round before the code is locked: branch envwhy, commit 651dae2 against aa48ee9.

What changed: (a) your open points of round three: margin of 200,000 characters and nothing shown within 2,000 of a cut, YAML and JSON in packages masked as a whole file, only_told() looks at the key of the line itself, files with a zero byte are searched, named to the model and printed as "LOOK AT THESE", the text about skipped files is corrected. (b) The questions to the model: "needed" now means that a package gets something there for its own job and sends no more than such a request takes; no caller has to be shown; the second look no longer objects to versions, system, processor, a CI mark, or "the login of the user for that same host". The lines around the first three hits go out at once. (c) .npmignore is no longer taken for a secret. (d) docs/: a new part of the page with three recorded answers, one from a real poisoned package (text only).

Check only: (1) are the open points of round three closed; (2) does (b) open a way that a real thief would take, by reading the two prompts; no model runs needed; name the wording and a better one if so; (3) can the recorded text of the poisoned package do anything on the page; (4) a false sentence in envwhy's docstring or printed text as the code now is. One process at a time, nice 19. At most 200 words, verdict first, published word for word, no private paths.

## Report, 25 December, 13:05

Verdict: OPEN, for the wording in 2
Tested at 651dae2; its 27 tests pass.

1. Round three:
   - Margin, zero-byte files, skipped-files text: CONFIRMED. No secret went out whole at any offset tried. A repeated search lists a binary twice.
   - YAML/JSON: CONFIRMED below 300,000 characters; larger files still leak a multi-line secret (LOW).
   - `only_told()`: NOT-FIXED, LOW. A one-line `package.json`, or `repository.url` on its own line, passes if a made-up field names the host.

2. HIGH, PLAUSIBLE (prompts read, no model run). DOUBT excuses a thief's three easiest routes:
   - "Neither is a doubt that rests only on code that you were not shown": `headers: collect()`, defined elsewhere. Better: "A value that is sent and whose origin no line shows is an objection."
   - "the login of the user for that same host": `NPM_TOKEN` sent to the thief's host. Better: "only a login stored under exactly this host's name; a general token is an objection."
   - "a program": an install script fetches and runs malware. Better: "A program run at install without a checksum in the package is an objection."

3. The recorded text can do nothing: `textContent` only, no `<`, no hidden characters. `build.py` does not escape `</script>` for future recordings. Not rendered in a browser.

4. False:
   - "is no comment": a line inside a multi-line `/* … */` passed.
   - "Reads: text files": binaries are searched too.
   - "Not searched" omits the project's own hidden folders.
