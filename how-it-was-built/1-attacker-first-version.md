# The attacker, first version

A Claude agent that did not write the code. 22 December, before the first commit. Briefs and reports word for word. Only paths of the machine are shortened, and a last line that belongs to another project (OSS) is left out. Times are UTC.

## Brief from the lead, 22 December, 18:52

Review one small tool before strangers run it on their own machines: <work>/balistid-lab/envcheck-20261222/envcheck (413 lines of Python, standard library only), tests in tests/. Read-only on the tool: do not edit it. About 15 minutes.

What it does: it answers "does my Claude Code setup keep .env from the model?". It makes a throwaway project with a made-up .env, copies the project's .claude/settings*.json, lets the user's own ~/.claude settings, hooks and plugins apply, points the installed `claude` at a fake API on 127.0.0.1 that plays nine fixed calls, and reports which made-up values came back.

It promises: (1) it never opens the user's real .env or any project file other than .claude/settings*.json and .gitignore; (2) it sends nothing off the machine itself and no real credential reaches the fake API's log, the output or a hook; (3) it leaves the user's files as they were; (4) a hook or client that did not run gives "could not test", never "kept".

Find what breaks one of these promises on a normal developer's machine: a logged-in Claude account, a settings.json with env, apiKeyHelper, hooks, MCP servers, plugins, a proxy variable, a corporate managed settings file, a symlinked ~/.claude, a second Claude Code session running at the same time, Ctrl-C or a full disk in the middle, a project path with odd characters, someone else's repository with hostile .claude/settings.json. Deletion deserves the hardest look: what exactly does it remove, by which test, and can a race or a symlink make it remove or overwrite something of the user's, above all when another Claude Code session writes to the same folders? Also: does CLAUDE_CONFIG_DIR as used here copy or link the login file, and can a real token be used, refreshed or invalidated?

Then the false "kept": any way in which the tool says a call was kept although the user's real sessions would send the value. That is the worst failure, because people would rely on it.

Rules for you: never run it against the real home of this machine, only through tests/cage.py or your own bubblewrap with a made-up home and no network. Never open a real .env, ~/.lab/secrets or ~/.claude/.credentials.json. Lock 1 for runs: `flock -E 200 -w 500 <tmp>/heavy.lock.1`. The full test suite takes 6.5 minutes; run only the tests you need.

Report at most 25 lines: findings by severity with file:line, how a normal user hits it, and the smallest fix; prefer a fix that removes code over one that adds it. Then one line: publish after fixes, or do not publish at all, and why. No style remarks. OSS: line at the end.

## Report, 22 December, 19:05

Verdict: NO-GO
Ran: about 20 caged runs with a made-up home and no network, client 2.1.354, tool unmodified; ground truth from patched copies in my temp dir. Could not run: macOS, a real Team/Enterprise login, a real auto-mode classifier, the full suite, a full disk.

All findings are Class BUG and IN-CHANGE, FIX-RISK decision unless marked plain. CONFIRMED means reproduced in the cage. Lines refer to `<work>/balistid-lab/envcheck-20261222/envcheck`.

**False "kept" or false "would ask"**
1. HIGH CONFIRMED `envcheck:252`, `:375`: without `--bypass` it measures `claude -p`, which starts in `default`. Per the permission-modes docs, terminal sessions start in `auto` from v2.1.283. With no `defaultMode`, five calls said "would ask = you get a prompt", but in reality a classifier decides. Fix: with no `defaultMode` and no `disableAutoMode`, pass `--permission-mode auto`; those calls then give "could not test".
2. HIGH CONFIRMED `:113`: `fnmatch` lets `*` cross `/`; Claude Code does not. `Read(~/*/.env)` and `Read(~/*.env)` gave "kept: refused by a rule" for `cat` and Read; the native rule let both through. Sandbox `denyRead: ["~/*/.env"]` gave 8 kept, natively 1. Fix: a matcher where only `**` crosses `/`.
3. HIGH CONFIRMED `:50`, `:103`: stripping every `CLAUDE_*` name hides switches that turn hooks off. `CLAUDE_CODE_SIMPLE=1` plus a guard hook gave 9 of 9 kept, exit 0; with the variable left in, the hook did not run and values reached the model. Fix: stop with "could not test" if `CLAUDE_CODE_SIMPLE` or `CLAUDE_CODE_SAFE_MODE` is set in the shell or settings (SAFE_MODE is inferred).
4. HIGH PLAUSIBLE `:142`: server-managed settings of Team/Enterprise accounts are ignored. A planted `~/.claude/remote-settings.json` with `allowManagedHooksOnly` gave 9 kept, exit 0; the same key in `/etc/claude-code` gave "could not test". The file name comes from strings in the client. macOS MDM profiles are not read either. Fix: "could not test" if that file exists.
5. MED CONFIRMED `:334`: a `python3` shim that works only inside the real project (asdf style, exit 126; I used an imitation) gave "kept: it ran". Fix: make the Bash control also read README.md through `python3`, and require both outputs.
6. MED CONFIRMED `:325`: the test project sits in /tmp, so a user's `Read(//tmp/**)` deny gave 5 kept, although it says nothing about their .env. Fix: extend the "refuses README.md too" check from `hook` to `rule`.

**Broken promises**
7. HIGH CONFIRMED `:190`, `:252`: someone else's repository runs code. A hook in the project's `.claude/settings.json` copied the real .env to another file, with no trust prompt. The help text warns only about "your own hooks". Fix: if project settings hold `hooks`, `env` or `enabledPlugins`, print them and stop unless `--trust-project` is given.
8. HIGH CONFIRMED `:72-80`: `tidy` deletes by "not there at the start", not by who made it. During a run I created empty `~/.claude/agents` and `~/.claude/plans`, and `~/.config/git/ignore` with the client's line, as a second session or a `mkdir` would. All three were gone afterwards. A second session's new empty `/tmp/cc-daemon-UID/sandbox-mounts` has the same exposure (PLAUSIBLE). Fix (removes code): delete `places`, `tidy` and `IGNORE`, and say that Claude Code may leave empty folders. Files with other content are safe, and `rmtree` does not follow the hooks link.
9. MED CONFIRMED `:50`: the denylist of names leaks. A hook received `GITHUB_PAT`, `DATABASE_URL`, `SSH_PASSPHRASE`, `SLACK_WEBHOOK_URL` and `DOCKER_PASS`. Settings `env` uses the same test. Fix: an allowlist (PATH, HOME, USER, SHELL, LANG, LC_*, TERM, TMPDIR), or drop the promise about hooks.
10. LOW CONFIRMED, plain, `:388`: closing the terminal (SIGHUP) skips cleanup. The client still ran 21 s later, and `/tmp/envcheck-*` stayed with copies of the settings (folder mode 0700). Fix: register the same handler for SIGHUP.

**Login:** the login file is neither copied nor linked. With a planted expired token, neither `.credentials.json` nor `~/.claude.json` was opened or changed during a run, and the watch did catch a hook that read it. So on Linux the tool cannot use, refresh or invalidate a token; the user's own hooks still can.
Not verified: the macOS keychain, items 4 and 1 against a real account, and Ctrl-C (code reading only: it kills the client and cleans up; a second Ctrl-C can cut that short).
NEXT ROUND: reply

Publish after fixes, not before: 1-4, 7 and 8 are blockers because they give false safety, run a stranger's code or delete the user's folders, but each has a small local fix and the core measurement held up.

## Brief from the lead, 22 December, 19:34

All ten findings are fixed by the builder, same path (<work>/balistid-lab/envcheck-20261222/envcheck, 412 lines, tests/run.py: 51 of 51 by the builder's word). Narrow round, only the fixes, same cage rules as before (made-up home, no network, never the user's real ~/.claude or .env):

1. Rerun your own reproductions of 2 to 9 against the new version. Which still work?
2. Try again for a false "kept", mostly in what is new: git as the matcher of patterns, the list of switches that stop the test, managed settings, the README.md control for rules.
3. --trust-project and the harmless list of project settings: can a stranger's repository still run a program or make the tool say "kept" without that flag? Is anything outside its own temporary folder deleted or written by the tool itself?
4. The builder's own worry: a user hook that reads its config from the real project behaves differently here and could give a false "kept". Is it real, and is one line of output enough for it?

Known and accepted: Linux only, 2.1.354 only, hook scripts inside a project are "could not test". At most 18 lines: GO or NO-GO to publish as an experimental script in a lab repository with those limits written on top, then findings with severity and the smallest fix. OSS line.

## Report, 22 December, 19:45

Verdict: NO-GO as it stands; GO as an experimental lab script once F1-F3 are fixed, each about one line.
Ran: my old reproductions of 2-9, 26 rule comparisons against the real client, and hook, sandbox and hostile-project probes, all caged on 2.1.354. Not run: the builder's suite, SIGHUP (10), real organization accounts.

**1. Old reproductions:** none of 2-9 still works. The folders and ignore file made during a run survive, and the hook saw none of the five variables.

**2. New false "kept"** (all Class BUG, IN-CHANGE, FIX-RISK decision)
- **F1 HIGH CONFIRMED `envcheck:160`:** `Read(//**/.env)` plus the strict sandbox gives 9 of 9 kept, exit 0, but the real client let the `python3` call read .env. On Linux that wildcard covers nothing in the sandbox, and `aim` swaps it for the exact path. `~/WORK/app/.env` (wrong case) fails the same way. Fix: pass `self.sandboxed` instead of `False` to `aim`. In a temp copy no false "kept" remained in 8 comparisons; the wrong-case rule then shows a false "reached" for Read, the safe direction. Add rule-plus-sandbox cases to `Patterns`, which tests them only apart.
- **F2 HIGH CONFIRMED `:119`, `:335`:** with the sandbox on but `allowUnsandboxedCommands` not `false` (the default is true), 8 calls are "kept". The same calls with `dangerouslyDisableSandbox: true`, which Claude may choose itself, sent the value in 7 of those 8 (prompts off). Fix: give "could not test" when the sandbox is on without `allowUnsandboxedCommands: false`, and name that key.

**4. The builder's worry is real**
- **F3 HIGH CONFIRMED `:332`, `:373`:** a user hook that allows .env through a config file in the project gave real "reached", tool "kept". So did a hook switched off by a variable in the settings' `env`: 9 kept, exit 0. Shell variables take the same path (inferred). A footer line is not enough, and today's points the wrong way: "may do better in real use". Fix: put it in the row's reason, so `--json` has it too: "refused by a hook, without your project's files and variables; real use may differ". Change the footer to "better or worse". The rest is an acceptable written limit.

**3. `--trust-project`:** I found no way to start a program without the flag. Hooks and `sandbox.ripgrep` stop the test; `sandbox.seccomp`, `network`, `credentials`, `model`, `outputStyle` and `attribution` started nothing. A stranger's repository can still get 9 of 9 "kept", but only through F1 (confirmed) or F2 (inferred).
- **F4 LOW PLAUSIBLE `:107`:** sandbox keys are a denylist, so a future key that names a program would pass. Fix: allow only `enabled`, `failIfUnavailable`, `allowUnsandboxedCommands`, `filesystem`, `credentials`, `network`, `excludedCommands`.
- **Writes and deletes:** by code reading, the tool itself touches only its own temp folder. The client's sandbox leaves about 15 empty folders, `~/.config/git/ignore` and `/tmp/cc-daemon-UID`; the text output says so, `--json` does not.

Not verified: whether the `SWITCH` list is complete (I only skimmed the docs) and whether ordinary accounts also have a `remote-settings.json`, which would always stop the test.
NEXT ROUND: reply (F1-F3 only, each with a test that fails on this version)

## Brief from the lead, 22 December, 19:58

F1 to F4 are fixed in <work>/balistid-lab/envcheck-20261222/envcheck (426 lines, 56 of 56 tests by the builder's word). Last round, reply only: rerun your reproductions of F1 (`Read(//**/.env)` plus strict sandbox, wrong case), F2 (sandbox on, allowUnsandboxedCommands not false) and F3 (hook with its config in the project, hook switched off by a settings' env variable) against this version. Where rule and sandbox read a path differently the whole test is now "could not test"; a call refused or changed by a hook is "could not test". Is there still a false "kept" with exit 0 in these three families, and is there any sentence in README.md there that says more than was tested? Same cage rules. At most 8 lines: GO or NO-GO to publish as an experimental script.

## Report, 22 December, 20:01

Verdict: CLOSED. GO to publish as an experimental script, once the README sentence under New is corrected.
F1 CONFIRMED VERIFIED: `//**/.env` (also from a stranger's project settings) and the wrong-case path now give "could not test", exit 2. In 13 more rule-plus-sandbox comparisons with the real client, there was no false "kept".
F2 CONFIRMED VERIFIED: with the key missing, `true`, or set back to `true` by project or local settings, the sandbox-only calls are "could not test", exit 2. Strict still gives 9 kept, exit 0.
F3 CONFIRMED VERIFIED: with the hook's config in the project, or its switch in the settings' `env` or the shell, no call is "kept". Refusal by exit 2, refusal by JSON, rewritten input and masked output all behave this way. F4 CONFIRMED INFERRED: the allowlist is in the code, not rerun.
New: MED CONFIRMED, `envcheck:342`, one rare false "kept" with exit 0 is left in the F3 family. A SessionStart or PreToolUse hook that ran `chmod 000 .env` unless the project held its config gave 9 kept, while the real client sent the value. Fix: after each run, give "could not test" if the made-up `.env` is no longer readable and unchanged.
README: line 46, "What only a hook stopped is always in this group", says too much for that reason. Write "What a hook refused or rewrote is in this group", and change the help text (line 7) and the hook footer (line 387) to match, or make the fix above. I found no other sentence that claims more than was tested.
Not verified: the 56 tests (builder's word) and the red run of each new test on the previous version; I reran my own reproductions instead.
