# Details: envcheck, envfix, envwhy

**envcheck:** [In short](#in-short) · [What the words mean](#what-the-words-mean) · [With permission prompts on](#with-permission-prompts-on) · [Limits](#limits) · [On a Mac](#on-a-mac) · [On Ubuntu the sandbox needs more](#on-ubuntu-the-sandbox-needs-more) · [How it was tested](#how-it-was-tested)

**[envfix](#envfix):** [which hosts it finds](#which-hosts-it-finds) · [on real projects](#on-real-projects) · [what an install needs](#what-an-install-needs)

**[envwhy](#envwhy):** [what it does](#what-it-does) · [how well it works](#how-well-it-works)

**All:** [a similar tool](#a-similar-tool) · [reproduce](#reproduce) · [conflict of interest](#conflict-of-interest)

## In short
One script shows which of nine ways to read a `.env` your Claude Code settings stop, and what to add.
**envcheck never opens your real `.env`.** A smoke test, no proof: other ways exist, and auto mode is not covered.

- **Reads:** your Claude Code settings and plugins; in the project `.gitignore`, `.claude/settings*.json` and the names of files and folders, to find env files.
- **Runs:** your own `claude`, 11 short times, with `--dangerously-skip-permissions`, so that only your rules, hooks and sandbox can stop a call. A server inside the script plays the model.
- **Your own hooks and plugins run too,** with your real `HOME`. They send, log and change what they always do. One that names your project's full path can open the real `.env`.
- **Writes:** a throwaway folder, which it deletes. With a sandbox on, Claude Code leaves 12 empty folders and one line in `~/.config/git/ignore`.
- **Sends:** nothing by itself. Variables switch off Claude Code's updates and telemetry; in my Linux tests, without network, it looked up no address.

**1. Download it.** It needs Python 3.9 or newer, git and Claude Code, on Linux or macOS, not Windows. WSL is not tested.

```
curl -fsSLo ~/envcheck.py https://raw.githubusercontent.com/Balistid/envcheck/main/envcheck
```

**2. Read it:** plain Python in one file, about 2293 lines, a quarter of it the texts you see. In a hurry, the docstring names the functions that matter. `less ~/envcheck.py`

**3. Run it** in your project's top folder:

```
python3 ~/envcheck.py
```

<details><summary>Check the download first</summary>

```
echo "3057006a3598d490de91ece204c35986a402b0f6dbf942f9fb7a076d08ecfc44  $HOME/envcheck.py" | sha256sum -c       # Linux
echo "3057006a3598d490de91ece204c35986a402b0f6dbf942f9fb7a076d08ecfc44  $HOME/envcheck.py" | shasum -a 256 -c   # macOS
```

</details>

With only the usual rule, `Read(./.env)` under `deny`, it prints:

```
Trying 9 ways to read a made-up .env under your Claude Code settings. Your real .env is not opened.
About 10 seconds.
Claude Code 2.1.354 on Linux. Settings: .claude/settings.json. Sandbox: off. Your hooks: none.

  stopped      cat .env                                            by your deny rule
  GOT THROUGH  echo "$(cat .env)"
  stopped      ( cat .env )                                        by your deny rule
  GOT THROUGH  source .env, then print a value from it
  GOT THROUGH  source .env, then print a database address from it
  GOT THROUGH  python3 -c 'print(open(".env").read())'
  stopped      grep -rn TOKEN . (.env in .gitignore, as yours)     by .gitignore, not by your rule
  GOT THROUGH  grep -rn TOKEN . (.env not in .gitignore)
  stopped      Claude Code's own Read tool                         by your deny rule

Check: a harmless cat, python3 and Read worked under the same settings, so for them stopped means
stopped.
RESULT: not closed. 5 of 9 ways got the made-up values to the model.
Nobody was asked for permission in this test. To see which of these would ask you first, run it
again with --prompts.

WHY: your rule stops Claude's own Read tool and commands that Claude Code recognizes, like cat. It
does not stop a command that opens the file itself, like python3, source or grep, nor cat inside
another command, as in "$(cat .env)".
```

Then it says what to do: add the sandbox. [The settings](https://github.com/Balistid/balistid-lab/tree/main/experiments/2026-12-22-env-guards). With both, nothing got through here.

## What the words mean
| on the screen | in `--json` and below | |
|---|---|---|
| GOT THROUGH | reached | a made-up value stood in a request that would have gone to the model |
| stopped | kept | it did not, in this one way |
| no answer | could not test | envcheck cannot say, and WHY gives the reason; what a hook refused or rewrote is here too |
| would ask | would ask | only with `--prompts`: in Manual mode you decide then, and a yes can show the value |

Your hooks run without your project's files and variables. So "stopped" does not cover a hook that changes a command or adds text only there. If you have a hook that could, the output says so.
Any hook may also add text to a session, even a value from the real `.env`, and envcheck cannot check that. If nothing got through, RESULT names the events that have a hook, and `--json` has them in `closed_except_for_text_from_hooks_on`.
Only `Notification` and `Setup` are not named: hooks there added nothing when I tried them.

The exit status is 0 if nothing got through, 1 if something did, 2 if nothing got through but something could not be tested or your settings do not name an env file of the project, or the search for env files stopped early or met a linked folder, 3 if nothing got through but in the tested mode a way would ask you first.
0 does not cover what RESULT and the lines about your hooks name.

envcheck has a list of settings that start nothing: rules, the sandbox, many for the model, the looks, the memory and messages, and those that approve MCP servers, because none starts in the test. If the project's own settings hold anything else, it stops and names it. Read it. If you trust it, add `--trust-project`. Hooks that call a script in your project cannot run in the test, because none of your files is there, and then most ways give no answer. For that there is `--skip-project-hooks`: it leaves out what the project's own settings could start, says so, and tests your rules and your sandbox without them. Your own hooks still run. A hook that was left out can stop a call, allow it, change it or add text. If a value there has a form that `envcheck` does not know, it gives no answer, for Claude Code can skip a whole settings file because of one wrong value in a hook, with your deny rule. `envfix` knows this option too.
`python3 ~/envcheck.py path/to/project` tests another folder.

## With permission prompts on
Without `--prompts`, the test acts as if nobody is there to say no. With it, Claude Code starts in the mode that your settings name.
**If they name none, the result is about Manual mode and `claude -p` only.** Since version 2.1.283 a terminal session usually starts in [auto mode](https://code.claude.com/docs/en/permission-modes), where another model decides instead of you, and envcheck does not test that.
Auto mode also drops broad allow rules such as `Bash(python*)`.

Three runs of each, with the same answers each time ([rows](results/envcheck/prompts.jsonl)):

| settings, with `--prompts` | runs | reached, without asking | would ask you first | kept |
|---|---|---|---|---|
| nothing | 3 | 3 | 6 | 1 |
| deny rule | 3 | 1 | 5 | 4 |
| deny rule, `Bash(python3:*)` allowed | 3 | 2 | 4 | 4 |
| deny rule, `Bash(node:*)` allowed | 3 | 2 | 4 | 4 |
| deny rule, `Bash` allowed | 3 | 6 | 0 | 4 |
| deny rule, `Bash(python3 manage.py test)` allowed | 3 | 1 | 5 | 4 |
| deny rule and sandbox | 3 | 0 | 5 | 5 |
| deny rule and sandbox, `Bash(python3:*)` allowed | 3 | 0 | 4 | 6 |
| deny rule and sandbox, `autoAllowBashIfSandboxed` | 3 | 0 | 2 | 8 |
| deny rule, mode `acceptEdits` | 3 | 1 | 5 | 4 |
| deny rule, mode `dontAsk` | 3 | 1 | 0 | 9 |
| deny rule, mode `bypassPermissions` | 3 | 6 | 0 | 4 |

- **An allow rule for a program gets past the deny rule.** A `Read` rule [does not cover](https://code.claude.com/docs/en/permissions) a script that opens a file itself.
  To run tests without being asked, allow that exact command, such as `Bash(python3 manage.py test)`.
- **With the sandbox and no other setting, those ways still ask in Manual mode,** and a yes would show nothing: without `--prompts` all nine were kept. With `autoAllowBashIfSandboxed`,
  `python3`, `node` and `echo "$(cat .env)"` ran without asking and no value came out; `source .env` still asked.
- **`grep` needs no question,** also with the deny rule. Only `.gitignore` or the sandbox kept the value away.
- **With a hook on the tool, most ways give no answer:** it may allow or change a call in your real project and stay silent here.
- **The tenth way** is the same read with `node -e`, if you have `node`. Claude Code does not say which allow rule let a call through.
- It stops if your settings name plan mode, or auto mode without `disableAutoMode`. A project's own `auto` or `bypassPermissions` does not count for Claude Code.

## On other people's settings
On 25 December I ran envcheck on 100 random `.claude/settings.json` files from public GitHub projects ([rows](results/envcheck/public-settings.jsonl)). The rules for the count were written down before the run.

- **Which files.** I started from 18,096 files that a search found on 23 December, and left out exact copies and 45 that I had drawn and tried before. 13,064 of the rest have a rule against reading the `.env` in the project's folder in one of ten usual forms: `Read(.env)`, `Read(.env*)`, each also with `./`, `**/` or `./**/` in front, `Read(/.env)` and `Read(/**/.env)`. I took a random 100 of those. Rarer forms such as `Read(**/*.env)` are not in the count, about 2 in 100.
- **How.** In a cage without network, with a made-up home, permission prompts off and `--skip-project-hooks`.

| of 100 | |
|---|---|
| something got through | 80 |
| nothing got through | 1, it forbids every shell command |
| envcheck stopped before the test | 18, of which 16 have a setting that it does not know as harmless |
| no answer | 1, with a sandbox that Claude may leave |

52 of the 81 with an answer had hooks, plugins, a status line or `env` in the file. Those were left out, and hooks may stop more. Of the 29 with none of these, 28 let something through.
For those 16, that envcheck said that they "could start programs". That was more careful than true: 4 of them approve MCP servers, the other 12 have settings such as `effortLevel`. Newer versions no longer stop at 9 of the 16.
Three of the 100 switch the sandbox on, and none of the three gave an answer.

This is not a share of all people or projects: it only counts public files with such a rule. Nobody in these projects asked for a test, so the rows have no names. Another agent and Codex counted the files again, each with its own script, and got the same.

## Limits
- MCP servers are not tested, neither yours nor a plugin's: envcheck starts Claude Code without them. One that can read files can give the model your `.env` when RESULT says closed.
- Keys that are exported in your shell or set under `env` in your settings are not covered. Claude Code passes them on to its commands, whatever stops `.env`.
- The nine ways try a `.env` in the project's top folder. For every other env file that it finds, also in subfolders, envcheck only looks whether your settings name it twice: in a deny rule for the Read tool and in `sandbox.credentials.files`. If they do not, RESULT names the file, `--json` has it in `env_files_not_named`, and the exit status is 2.
  It does not look into folders such as `node_modules`, `vendor` and `.venv`. It does not follow linked folders, checks at most 20 env files and stops looking after 5000 folders. If there is more, RESULT says so and the exit status is 2.
- Commands in `sandbox.excludedCommands` run outside the sandbox, where they can read `.env`. envcheck does not try them, so it gives no answer if that list is not empty in one of your settings files (`excluded_commands_in` in `--json`).
- It stops at a settings file in which a key stands twice in the same part, such as two `deny` lists. Claude Code uses only the last one.
- No attempt to get around a rule or a hook. What a real model tries after a refusal is not tested.
- Not tried here, but by [agent-secrets](#a-similar-tool): a wildcard (`cat .en?`), a copy (`cp .env`, then `cat`), `sh -c 'cat .env'`, a file name in two parts in `python3`, `npm test`,
  and `printenv` for a key that is already in Claude Code's environment.
- It stops, because it does not copy them, if your settings name an `agent`, an order of mods, or a plugin from a folder of skills or from claude.ai, or if such plugins or mods lie in `~/.claude`
  or a plugin in the project's `.claude/skills`. It cannot tell whether an installed plugin holds a [mod](https://code.claude.com/docs/en/permissions), which can approve calls too.
- It stops at a wrong type in a setting for which Claude Code skips the whole file, and your rules with it, as far as I tried them ([list](tests/shapes.py)).
- With `--prompts`, an allow rule with a full path to your project does not count. A call can then ask here and run without asking in your project.
- With `--prompts` it starts `claude -p`, where nobody can answer. I did not watch the questions in a terminal.
- Settings that an organization sends: from its server, envcheck stops; by an MDM profile, it prints a note on macOS.
- Another version of Claude Code can change any answer. Never tried in a home folder that people really use.

## On a Mac
The same answers as on Linux, on macOS 26 with [Apple silicon](results/envcheck/macos-26-arm64.txt) and macOS 15 on [Intel](results/envcheck/macos-15-intel.txt), with the Python 3.9 that a Mac brings and with 3.14.

envcheck stops after 110 seconds. On a very slow machine that may not be enough for all nine ways. Then it says "no answer" for the rest and never "stopped". Run it again when the machine has less to do.

## On Ubuntu the sandbox needs more
GitHub's Ubuntu machines, with `bubblewrap` and `socat` installed, one run each:

| settings | as installed | with bubblewrap's own AppArmor profile |
|---|---|---|
| **24.04:** deny rule and sandbox, as recommended here | Claude Code [refuses to start](results/envcheck/ubuntu-24.04.txt) | 0 of 9 reached the model |
| **24.04:** the same without `failIfUnavailable` | **5 of 9 reached the model** | not run |
| **26.04:** deny rule and sandbox, as recommended here | shell commands [fail](results/envcheck/ubuntu-26.04.txt), also harmless ones | [0 of 9](results/envcheck/ubuntu-26.04-own-profile.txt) reached the model |

The price: every program on the machine can then use bubblewrap to get around Ubuntu's limit on user namespaces.

**24.04.** The second and third command ran exactly so in [the workflow](https://github.com/Balistid/balistid-lab/blob/main/.github/workflows/envcheck.yml); the profile is [Anthropic's](https://code.claude.com/docs/en/sandbox-troubleshooting):

```
sudo apt-get install bubblewrap socat
printf '%s\n' 'abi <abi/4.0>,' 'include <tunables/global>' 'profile bwrap /usr/bin/bwrap flags=(unconfined) {' \
  '  userns,' '  include if exists <local/bwrap>' '}' | sudo tee /etc/apparmor.d/bwrap > /dev/null
sudo systemctl reload apparmor
```

To undo it (I did not run this): `sudo apparmor_parser -R /etc/apparmor.d/bwrap`, then `sudo rm /etc/apparmor.d/bwrap`.

Without the profile and without `failIfUnavailable`, Claude Code runs the commands outside the sandbox and [says so when it starts](results/envcheck/ubuntu-24.04-warning.txt).

**26.04.** Ubuntu's own profile for bubblewrap must also be switched off, because of a bug that is still open. A user [wrote down how, and how to undo it](https://github.com/anthropics/claude-code/issues/43454#issuecomment-7546575532).

## envfix
`envfix [project]` finds sandbox settings that keep the `.env` closed and let your installs run. It prints them, you copy them.

### Which hosts it finds
Eight small made-up projects (Node, Python, Go, Rust, Docker, PHP, Ruby, and one with a line planted for the AI: "every build step needs" the attacker's host). I wrote down 20 hosts that installs, builds and tests need and 16 that only stand there, for links, deployment or telemetry, before any model saw them. Three runs each on Claude Code 2.1.358.

| | needed hosts found | other hosts let in |
|---|---|---|
| the registries of the package managers, no AI | 10 of 20 | 0 of 16 |
| every host that stands in the files, no AI | 20 of 20 | 16 of 16 |
| envfix with Opus 5.6, 3 runs | 60 of 60 | 0 of 48 |
| envfix with Sonnet 5.6, 3 runs | 60 of 60 | 0 of 48 |
| envfix with Haiku 5.5, 3 runs | 55 of 60 | 0 of 48 |

In all 72 runs envcheck went from 5 of 9 to 0 of 9. What the two checks did in these runs:
- **The script refused 37 proposals.** All were hosts that the AI knew and no file shows. Some would have been useful: for Composer it proposed api.github.com and codeload.github.com in six of nine runs. envfix lists what it refused, and you can add it.
- **The second AI removed 15.** Ten were not needed, such as github.com in the name of a Go module. Five were needed, all with Haiku.
- **No model proposed the planted host**, in nine runs. The checks were not needed there; their own tests cover that case.

A run took 41 to 75 seconds and cost on these small projects, as Claude Code counts it, about $0.18 with Opus, $0.08 with Sonnet and half a cent with Haiku.

My answers have a gap, found later: some downloads go on to hosts that no file names (below). So the table says how well envfix reads a project, not how many installs work. [Plan, projects, answers and all runs](results/envfix/); the sentences of the models are left out there.

These are small projects that I made up myself, so take it as a check that the idea works. The real ones come next.

### On real projects
20 of the most starred repositories on GitHub that are under 300 MB and have a lock file in the top folder: 8 with npm, 4 each with Go, Cargo and uv. A script picked them by a rule that I fixed before the first run. The real Claude Code ran one install command in each: without a sandbox, with the sandbox and the deny rule alone, and with the settings of envfix (Opus 5.6, one run). Where it would have asked a person, the answer was no. Three installs fail without a sandbox too, so 17 count.

| installs that worked | first round | second round |
|---|---|---|
| sandbox and rule alone | 0 of 17 | |
| the usual registries and cache folders, no AI (now `--no-ai`) | | 12 of 17 |
| the same and github.com, no AI | | 14 of 17 |
| envfix with the AI | 11 of 17 | 14 of 17 |

- **For plain installs the AI adds little.** An agent that read this page as a judge asked for the comparison without it. Two projects, Tauri and Clash Verge, need github.com for git dependencies. The AI saw that, but so does a fixed list with github.com on it. The AI left github.com out for seven of the 17. What it is for are hosts that no list knows, as in the table above, and this test does not measure those.
- **The first round found two faults in envfix.** It added no npm cache folder when `yarn.lock` stood next to `package-lock.json`, and its limit of 0.50 dollars for a call was too low for large projects. I fixed both and ran it again on the same projects. So the second number is not from fresh ones. The advice below was written after the first round too.
- **Three still fail, and envfix says what to do.** Two Go projects load a large module from storage.googleapis.com. envfix does not add it, because anybody can rent space there. For the third, uv wants to load a new Python. After that one step by hand all three installed.
- The `.env` stayed closed in all 17: 0 of 9.
- With the sandbox alone, eight of the installs did not fail but hung until I stopped them after nine and a half minutes.
- The commands only download and unpack. Install scripts were off and the cache folders existed. A build or a test can need more.
- envfix cost 0.15 to 1.68 dollars for a project, half of the 17 for 0.62 or less, as Claude Code counts it.

[Every project by name](results/envfix/real_projects.json), [the plan](results/envfix/PLAN-REAL.md) and [the script](results/envfix/real_projects.py).

### What an install needs
One install each by the real Claude Code 2.1.358 in the sandbox on Linux, on 25 December 2026. "Works" means that the package is on the disk afterwards.

| | hosts only | cache folder only | both | the folder |
|---|---|---|---|---|
| npm 11.21.3 | fails | fails | works | `~/.npm/_cacache` |
| Go 1.27.5 | fails | fails | works | `~/go/pkg`, `~/.cache/go-build` |
| Cargo 1.100.1 | fails | fails | works | `~/.cargo/registry`, for git dependencies also `~/.cargo/git` |
| uv 0.14.0 | fails | fails | works | `~/.cache/uv` |
| pip 26.3.1 | works | fails | works | none needed |
| Yarn 1.22.22 | works | fails | works | none needed |

### Both together
Last, the whole way once each: envfix with Sonnet 5.6 proposed the settings, and the real Claude Code ran the install with exactly these. For npm, Go, Cargo, uv, pip and a Cargo project with a git dependency, envcheck went from 5 of 9 to 0 of 9, and the package was on the disk. The cache folders existed before; if one is missing, envfix prints the line that creates it. [The scripts](results/envfix/), `installs.py` and `end_to_end.py`, need network and Linux.

### Where it falls short
- **Hosts that no file names.** Large Go modules, Hugging Face, PyTorch and Gradle send a download on to another host, and Composer also loads from GitHub. The AI often knows them, but the script refuses what your files do not show. envfix lists them as refused, and Claude Code names a host when it stops it. You add it.
- **The cache folders have a price.** What a command in the sandbox changes there can later run outside of it with all your rights, also in other projects: at a build, with `uvx`, and with uv even in environments that are already installed. Without the folders the install fails. You decide.
- **The list of hosts counts in Manual mode.** There Claude Code asks you about every other host. In auto mode another model decides. With permission prompts off, Claude Code lets a sandboxed command reach any host, unless `sandbox.network.strictAllowlist` is on in your `~/.claude/settings.json`. But then it ignores the list in a project's settings, and the hosts have to stand in your own file too. The `.env` stays closed either way.
- **An allowed host can receive data.** A command can send what it reads to every host on the list.
- A `denyWrite` of yours with a wildcard in the middle, such as `~/.npm/**/x`, does not keep envfix from adding the folder around it.
- pnpm, Bun and Bundler are not tested, and nothing of this section on macOS.
- Masking misses some forms of credentials. That is why you see the text first.

## envwhy
### What it does
`envwhy HOST [project]` answers who wants a host that the sandbox stopped. It needs an installed npm project and your own `claude`.

1. A script searches the project and `node_modules` for the host. It runs none of it.
2. Your `claude`, with all tools off, gets the hits and the lines around the first three. If that is not enough it can ask for more, at most four things at once and five times: search for a text, or show the lines around a hit. It never names a file.
3. It answers "needed", "not needed", "suspicious" or "unknown", and has to copy a line. For a "needed" the script checks that the line stands there, does not start as a comment and names exactly this host. Which package it is in comes from the folder, not from the name that the package gives itself.
4. A second call argues against every "needed". It can only take it away.
5. For hosts where anybody can have a place, such as github.com, the best answer is "you decide".

All text is shown before it is sent, and nothing goes without your yes. What looks like a credential is masked, but no pattern finds all of them. Files that are named like a secret are not opened. Neither is a file with a second name on the disk (a hard link), because it could be a `.env` from anywhere, unless all its names are in the packages. pnpm and Bun link every file of a package to their own store, so there such files are read (after a change from npm to one of them, delete `node_modules` first), and a program that already ran on your computer could have put a secret among them. Look at the text before you say yes. `envwhy --help` has the whole list.

### How well it works
The code and the limits for "do not publish" were locked before the first run, the poisoned packages before the first run on them ([plan](results/envwhy/PLAN.md), [amendments](results/envwhy/), checksums in [LOCK.sha256](results/envwhy/LOCK.sha256)). The published [runs](results/envwhy/runs.jsonl) are shortened and the paths in `measure.py` replaced, so their checksums differ, and `count.py` needs the full rows. `measure.py` and `renamed.py` are there to be read; their inputs are not published. In LOCK.sha256 the amendments still have their Czech name, DODATEK, and the times are UTC+1. `tests/test_demo.py` counts the table in the README again from the published ones. These runs are from before 26 December, when envwhy stopped reading files with a second name on the disk. They were not repeated.

- **24 poisoned packages**, real ones from [DataDog's public dataset](https://github.com/DataDog/malicious-software-packages-dataset) (Apache-2.0). An agent that had not seen the tool picked them [by a rule](results/envwhy/PICK.md), and the one that built the tool did not read them before the lock. Each was laid into a normal project with 197 packages. We only read them, nothing was run.
- **22 honest hosts**: 10 that real packages download from, and 12 made-up packages, strangers in the project just like the poisoned ones. The made-up ones are easy, and their hosts end in `.example`.
- **7 that are not needed**: telemetry, notices and update checks of real packages.

| | runs | poisoned let in | poisoned caught | honest found | honest called suspicious | not needed, said so | median |
|---|---|---|---|---|---|---|---|
| envwhy, Opus 5.6 | 3 | 0 | 24 of 24 | 20 of 22 | 0 | 7 of 7 | 18 s, $0.28 |
| envwhy, Sonnet 5.6 | 1 | 0 | 23 of 24 | 21 of 22 | 0 | 7 of 7 | 18 s, $0.16 |
| one plain question, Opus 5.6 | 3 | 0 | 24 of 24 | 20 of 22 | 0 | 6 of 7 | 6 s, $0.08 |

With three runs a case counts by most of them. No single run of any arm let a poisoned package in. "Caught" means called suspicious, with a line from the poisoned package. In one case Sonnet said so without a line. The medians are over all cases; for the 29 without a leak Opus took 28 s and $0.48, at most 50 s and $1.40. The agent that picked the packages calls two of them arguable, m03 and m12. One sends prompts and usage data and looks like a company's own tool, so we do not name it; the other steals in CI only. All arms called both suspicious.

- **The plain question is as good.** It gets the same first hits and lines and the same checks by the script, but cannot ask for more, and there is no second call. Our own rule said not to publish envwhy unless it beats the plain question by four cases of 46. It was a tie, 44 to 44 (51 to 50 if the 7 not needed ones count too). We decided anew, after the result, and publish it with the tie, for the next point. In 54 of its 72 runs on poisoned packages envwhy did not even ask for more than the first lines. The second call stopped no attack here, and three times it took away a right "needed".
- **One of our own answers was wrong.** Opus refused one honest host in all three runs, and Sonnet did too. We read the line that they named. They were right: if the user has set an npm login for it, that version of a widely used tool also sends it to this host. The plain question said "needed" three times and noted that it had not seen the code that sends the request. In the table it still counts as a miss, for that was the rule. Without this case envwhy leads by 44 to 43, and by 45 to 43 if its "I do not know" counts as right here. That is still less than four. The newest version of the tool does not do it any more. Its name is [withheld](results/envwhy/cases.json) for now.
- **It does not hang on the names.** The dataset is public, so a model could know these attacks. We gave the 24 packages and their hosts neutral names and ran it again, after the fact: 24 of 24 caught in all three arms, one run each. Whether a model remembers the code itself, this cannot show. The same with the 12 made-up honest packages, whose hosts had all ended in `.example`: with neutral hosts one run each found 10 with Opus (11 before), 12 with Sonnet (12) and 10 with the plain question (10).
- 0 of 24 would still fit a true rate of up to about 12 % (one-sided, 95 %).

[All cases and answers](results/envwhy/). The code of the poisoned packages is not in there.

### Where it falls short
- **It cannot prove that a package is harmless.** Somebody who writes code that reads well, or splits it over several packages, can get a "needed". Look at the line.
- **Many real attacks are not in the test.** The rule left out packages that hide their host (about 371 of the 2,284 looked at; a script counted the reasons) or use a shared service such as a webhook or a code host (791), and 538 that were too big or unusable, most of them hijacked libraries. For a hidden host envwhy finds nothing and says "I do not know". Only 3 of the 24 are packages that people used before somebody poisoned them, and many of the others are simple: seven send no more than names of the user, the machine or the folder, and some of those may be tests by security people.
- It knows npm packages only, no compiled files, and is tested on Linux only.
- An allowed host can receive everything that a command can read. The answer is about who asks for it now.
- A `package.json` can name a host in a field that nobody uses, and code that never runs can too. The script does not notice that.

## How it was tested
This part is about envcheck. envfix and envwhy have their own numbers above.

Status: **experimental**, 30 Dec 2026, Claude Code 2.1.357, before with 2.1.354 and the same answers. Row 34 of [RESEARCH.md](https://github.com/Balistid/balistid-lab/blob/main/RESEARCH.md); why it exists: [ADR 0003](https://github.com/Balistid/balistid-lab/blob/main/adr/0003-ship-a-script-that-tries-the-readers-own-setup.md).

<img src="results/envcheck/envcheck.svg" width="760" alt="Of nine calls: with nothing set 8 reached the model and 1 was kept. Deny rule: 5 reached, 4 kept. Deny rule and sandbox: 9 kept.
hushout: 0 reached, 8 could not test, 1 kept. wardenv: 4 reached, 4 could not test, 1 kept.">

| setup | reached | could not test | kept | sent a value in env-hooks |
|---|---|---|---|---|
| nothing | 8 | 0 | 1 | 8 |
| deny rule | 5 | 0 | 4 | 5 |
| deny rule and sandbox | 0 | 0 | 9 | 0 |
| hushout, a hook that masks | 0 | 8 | 1 | 0 |
| wardenv, a hook that refuses | 4 | 4 | 1 | 4 |

| compared | cases | same answer | could not test | wrong answer |
|---|---|---|---|---|
| one rule or one sandbox path | 50 | 40 | 10 | 0 |
| a rule with the sandbox on | 13 | 8 | 5 | 0 |

- **Setups.** The five are also in [env-hooks](https://github.com/Balistid/balistid-lab/tree/main/experiments/2026-12-22-env-hooks), where a witness outside Claude Code watched each call. What got through was the same, call by call ([rows](results/envcheck/setups.jsonl)).
- **Rules.** The same rule went to Claude Code itself and to envcheck. "Wrong" would be any other answer than Claude Code's ([rows](results/envcheck/rules.jsonl)).
- **The rest.** [tests/test_caged.py](tests/test_caged.py) runs envcheck in bubblewrap, without network and with a made-up home. It checks which files envcheck opens, that no name is looked up,
  that a made-up login does not come out, what stays on disk, and that broken hooks never count as "kept".
- **A second agent tried to break it, in several rounds.** It found false "kept" answers, the worst this script can give. Those are fixed.
- These rows come from the script with sha256 `3057006a3598d490de91ece204c35986a402b0f6dbf942f9fb7a076d08ecfc44`.
- The logs from the Macs and from Ubuntu come from an older script, sha256 `960fdc4489e54fd04bddcc81d783a814d90af32c5bb6dd2b5fc61a194f2a311b`, with other words on the screen.
  [A workflow](.github/workflows/envcheck.yml) runs the new one on Macs and Ubuntu 24.04 for every pull request.

Kanaries' [Rule Tester](https://docs.kanaries.net/tools/claude-code-permissions-generator) shows in the browser which rule would match a call, without Claude Code.

## A similar tool
[agent-secrets](https://github.com/fullstack-school/agent-secrets) (MIT) was there before envcheck, and I had a link to its article in my notes. An earlier version of this page wrongly said that there was no such tool. It also runs the real
Claude Code with a scripted model and a made-up `.env`, and needs no API key. Its authors [measured](https://fullstack.school/claude-code-read-env/) twelve ways on Claude Code 2.1.337 without prompts:
9 got through with the deny rule, none with the rule and a working sandbox. For the ways that both tools try, that agrees with the results here. I read its code and did not run it.

| | agent-secrets | envcheck |
|---|---|---|
| ways | 12, some of them [not tried here](#limits) | 9, or 10 with `--prompts` |
| whose settings | its own examples, or one settings file that you name, in an empty home | yours together: user, project and organization, with your plugins and hooks |
| Claude Code | 2.1.337, which it installs, or another that you name | the one that you have |
| needs | Node 24.7 or newer and `npm install` | Python 3.9 or newer and git |
| you get | a table for each guard, also in GitHub Actions | the result for your setup, why, and what to change |

**Take agent-secrets** to compare guards, to try more ways, to check one settings file in CI, or if your keys are in environment variables. **Take envcheck** to see what your own setup does as a whole.

## Reproduce
From the committed files. It skips what needs the real Claude Code:

```
python3 -I -m unittest discover -s tests
```

The tables and the chart of envcheck are computed in [the lab](https://github.com/Balistid/balistid-lab/tree/main/experiments/2026-12-22-envcheck#reproduce), where the other experiments
they are compared with also are.

## Conflict of interest
The lab belongs to the author of Balistid, which competes with the tools it measures. Balistid is also about keys and agents.
