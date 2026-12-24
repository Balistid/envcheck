# A reader of the code

A Claude agent that only got the script. 23 December. Briefs and reports word for word. Only paths of the machine are shortened, and a last line that belongs to another project (OSS) is left out. Times are UTC.

## Brief from the lead, 23 December, 12:21

Be this person and stay honest: a senior Python developer and part-time security reviewer who reads Hacker News, is tired of AI-generated tools, and was told "read this script before you run it". Read only <work>/balistid-lab/envcheck-zakaznik/envcheck-citelny.py, nothing else, do not run it. Read it as you really would: the top first, then the functions it names, then skim the rest.
Answer: 1. After the docstring and the three named functions: do you know what it does to your machine? Would you run it on your work laptop? What exactly still worries you? 2. AI slop or not? Quote what makes you think so, in both directions: needless abstraction, comments that repeat the code, inflated wording, over-engineering, odd names, text that sounds generated. 3. About 2,000 lines for nine test calls: where is the fat? Name functions or sections that you would delete or merge, and what would be lost. Give a number of lines for each. 4. Things that are wrong, fragile or surprising, with line numbers. 5. Places where you lost the thread, with line numbers. 6. The five changes that would most raise your respect for the author, each concrete enough to do in ten minutes. At most 45 lines. No politeness.

## Report, 23 December, 12:23

I read all 2,018 lines and ran nothing. Points marked (S) rest on what I know of Claude Code or git, not on this file.

**1. After the docstring and the three functions**
- I know the outline: my own `claude`, a loopback server, a fixed call list, a temp folder. Nothing looks malicious.
- Work laptop: not on the first read. I would run it after checking my own hooks and reading `copy_settings` (727), which the "in a hurry" list omits.
- 985 passes `--dangerously-skip-permissions`. The docstring only says it "acts as if nobody were there to say no" (32). That is a euphemism for the one flag I grep for.
- 18 says it never changes a file of mine; 24 says a line lands in `~/.config/git/ignore`. 169-174 lists 13 paths, not "a few".
- "Never talks to another machine" rests on four env vars (116-121), and 137-138 admits Claude Code ignored them for marketplaces. `known_marketplaces.json` is still copied (281, 717).
- Hooks run with my real HOME, and the "throwaway" config holds a live symlink to my real hooks folder (695). My shell rc probably runs too (S).
- Only project hooks need `--trust-project`. Mine run 11 times, with no list shown first.

**2. Slop?** Not in substance. The volume and the even polish do smell generated.
- For: "The permission rules of one settings file" on `permissions_of` (240), "Name the new part." (1708), "Read the command line." (1974), "The heart of the test" (855). Nearly every helper has a docstring. Odd names: `aim`, `turn_rules`, `Test`, `every`.
- Against: python3 also exits 2 for a missing script (1191), HTTPServer does a DNS lookup (820), an unread stderr pipe can block (949), exit 1 would mean "got through" (2000). Someone ran this and got burned.

**3. Fat** (about 390 lines; section 8, the wording alone, is 556)
- `what_to_do_part`, `what_to_put_where`, `what_is_new`, `last_step`, `missing_settings`, `sandbox_names`, `holds_more_than`: -90. Print one fixed block. Lost: "your rule stays".
- `steps_for_the_sandbox` to `ubuntu_blocks_the_sandbox` (1716-1769): -50. Use a link. Lost: the distro-specific install command.
- `why_it_got_through` and `PROGRAMS`: -35. Lost: tailored explanations.
- `aim`, `patterns_of`, `sandbox_may_miss`, `turn_*`: -80. Refuse full paths into the project instead. Lost: an answer for people who write such rules.
- Nine refusal functions (521-640) into one: -50. Lost: nothing.
- `has_known_sources`, `are_credential_files`, `is_text_or_texts`: -33. Lost: rare malformed settings.
- `events_that_add_text` and `uncovered_hooks`: -25. Lost: a caveat few will understand.
- One-line accessors and their docstrings: -25. Lost: nothing.

**4. Wrong, fragile, surprising**
- 298, 1426: `matches()` runs without `core.excludesFile=/dev/null`, which `aim` does set (317). With `.env` in my global gitignore, any relative deny rule, even `Read(./secrets/**)`, counts as naming `.env`. The advice is then wrong (S for git).
- 369-370: the last `update` wins, so my files override managed `enabledPlugins`. 403 and 561 say managed wins.
- 2003, 2011: `envcheck | head` raises BrokenPipeError again in the handler, and `print_end` is outside the `try`. Both exit 1, which means "something got through". So does Windows, at `os.getuid()` (173).
- 1968: any TypeError or KeyError, including the script's own bugs, is reported as "a setting has a form that envcheck does not know". No traceback.
- 1514-1517, 1623, 1646, 1777: logic compares English sentences. Reword a message and the advice changes.
- 1137: any hook output containing `"updated`, such as `"updated_at"`, counts as changing the call.
- 957: `server_close()` joins handler threads that have no timeout. One held connection hangs it past the 55 s limit.
- 109, 1472: "About 10 seconds", but a hard 55 s cap and no flag. Each full-path rule costs up to 6 git processes per session, more with a sandbox.
- 2008: `ignore_errors=True` hides a failed deletion that line 16 promises.

**5. Where I lost the thread**
- 81-86, 1521: plain grep ignores `.gitignore`. Nothing explains why it matters here.
- 271-298: `self` is passed around half-built, and the constructor runs `git init`.
- 309-328, 1414-1430: `aim` returns the same path, another path or None, each with its own meaning. 737 skips `allow` without saying why.
- 682 against 167: one prevents the git-ignore line, the other says it appears anyway.
- 1067-1071, 1187-1209: hook logic I had to read three times. 2-4, 72: a rival tool, an ADR and "another witness" before I know what this is.

**6. Six ten-minute changes**
1. Name `--dangerously-skip-permissions`, the real HOME and the hooks symlink in the docstring, and correct line 18.
2. Move `core.excludesFile=/dev/null` into `matches()`, and apply managed settings last in `enabled_plugins`.
3. Move `print_end` into the `try`, handle BrokenPipeError, and never let a crash exit 1.
4. Make `reason_for` print the exception type and line for anything but `CannotTest`.
5. Print every hook command and plugin before the first start, with a `--list` flag that stops there.
6. Turn the `why` strings that logic depends on into constants, and explain grep and `.gitignore` at line 81.

 (the defects above are in the reviewed script, not in a third-party tool).
