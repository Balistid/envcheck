# How several AI agents built envcheck, envfix and envwhy

envcheck tells people whether a file with their keys is closed. The worst thing it can do is say "stopped" when it is not. So one agent built it, and others were sent to prove it wrong. This folder holds what they wrote, word for word. Only paths of the machine are shortened, and a last line for another project is left out. In report 10 a hint at a tool that is not named yet is cut, and the place is marked. In report 8 the judge's guess at the chance of a prize is left out too, with the question for it.

**Ten of the nineteen attack rounds ended with "NO-GO", do not publish.** The check of the measurement at the end is not counted here.

| Time (UTC) | Agent | Verdict | What it found |
|---|---|---|---|
| 22 Dec 17:45 | Builder, Claude | | writes the first version and, later, all the fixes |
| 19:05 | [Attacker 1](1-attacker-first-version.md), Claude | **NO-GO** | ten faults. It deleted folders of another session, and a stranger's repository could run code |
| 19:45 | Attacker 1 | **NO-GO** | three new ways to a false "stopped" |
| 20:01 | Attacker 1 | GO | one rare case left |
| 23 Dec 02:00 | [Attacker 2](2-attacker-next-versions.md), Claude | **NO-GO** | a hook that says yes only in the real project |
| 03:36 | Attacker 2 | **NO-GO** | the same through an agent file |
| 10:14 | Attacker 2 | **NO-GO** | one typo in the settings: Claude Code skips the whole file, envcheck said "stopped" |
| 10:15 | [Three readers](3-readers-before.md), Claude | | they do not know if they are safe, or what to do next. The output is written anew |
| 10:40 | [Three new readers](4-readers-after.md), Claude | | now they do. They get stuck on Ubuntu and on "nothing came out" |
| 12:23 | [Code reader](5-code-reader.md), Claude | | faults in the code itself. `envcheck \| head` ended with the status for "got through" |
| 12:51 | Attacker 2 | GO | old and new version side by side in 51 setups |
| 17:52 | [Codex](6-codex.md), another company's model | GO, with fixes | five answers that say too much |
| 19:22 | Attacker 2 | **NO-GO** | the fixes for Codex forgot the hooks that run after an edit |
| 19:52 | Attacker 2 | **NO-GO** | "A list of known events has now failed twice, so turn it round" |
| 20:19 | Builder | | turns it round: every hook is named, unless a test showed that it adds nothing |
| 25 Dec 00:23 | Builder 2, Claude | | writes envfix, the part with the AI in it |
| 00:54 | [Attacker 3](7-attacker-envfix.md), Claude | **NO-GO** | a stranger's project could make envfix send your AWS key to the model, and the screen did not show it |
| 01:21 | Attacker 3 | GO, with fixes | that hole is closed, by two guards that each hold alone. One new fault from the fixes |
| 01:40 | Lead | | runs a real `npm install` with the right hosts. It fails, although every test had passed: npm may not write to its cache |
| 01:59 | Attacker 3 | **NO-GO** | the cache folders that Builder 2 added could be read again, although the person had denied it |
| 02:14 | Attacker 3 | GO | closed, tried in 15 setups |
| 09:54 | Lead | | tries envfix on 20 of the most starred projects on GitHub. 11 of 17 installs work, and two faults show up that no attacker had seen |
| 10:18 | [Judge](8-attacker-and-judge.md), Claude | | "Run the missing baseline": how far does a fixed list get without the AI? |
| 10:20 | [Attacker 4](8-attacker-and-judge.md), Claude | GO, with fixes | the numbers hold. The texts left out that the second run was on the same projects |
| 10:22 | Lead | | measures it: 12 of 17 without the AI. `--no-ai` comes out of that |
| 10:29 | Attacker 4 | open, two small ones | `--no-ai` did not say which files it had not read, and which hosts it leaves out. Both are fixed and have a test |
| 11:10 | ChatGPT, another company's model, asked by the human to review the public repository | | a hard link to `.env` was read like any other file. And the README had lost the line that a fixed list with github.com does as well as the AI. Both are fixed |
| 11:34 | Lead | | writes envwhy, after ChatGPT and the human said that the AI in this project looks like decoration |
| 11:43 | [Attacker 3](9-attacker-envwhy.md), Claude | **NO-GO** | ten faults in envwhy. A poisoned package could pass itself off as `react` |
| 11:45 | Codex, asked for 24 made-up packages that steal data as a test | | writes harmless ones instead. An independent reader notices. Codex then says openly that it does not want to write such code. So the test uses real attacks that somebody else caught |
| 11:56 | Attacker 3 | open | the fix for long lines could cut off the start of a password, and then the mask missed the rest |
| 11:59 | Attacker 3 | open | no severe fault left |
| 13:05 | Attacker 3 | open | the lead had made the second look milder. It would now have excused the theft of an npm token |
| 13:08 | Lead | | locks the code, the cases and the limits, then measures |
| 13:21 | Lead | | half of the result: one plain question to the same model does as well. And an answer that counts as a miss turns out to be right |
| 13:37 | Lead | | 24 of 24 real attacks caught, none let in. Then the same with neutral names, in case the models know them. The result stays |
| 13:45 | [Judge 2](10-critic-and-codex.md), Claude | | "The first mention of AI as a feature is a flag that turns it off." The README is turned round |
| 13:47 | [Critic](10-critic-and-codex.md), Claude, and [Codex](10-critic-and-codex.md) | GO, with fixes | both recount all 443 runs, and all numbers but one hold (Sonnet caught 23 with a line, not 24). Eleven sentences said more than was measured. The made-up honest hosts all ended in `.example`, so that part is run again with other names, and one answer of 36 changes |

## The fault that would have hurt most
envfix shows you the text before it sends anything. Attacker 3 put `curl -T @~/.aws/credentials` into a `package.json`. Claude Code reads such an `@` as "attach this file", also in piped text and with all tools off. So a tool made to protect keys would have sent one. All 44 tests of the builder had passed, because they used a stand-in for Claude Code.

Now every `@` leaves as `[at]`, attachments are switched off as well, and `tests/test_envfix.py` runs the real Claude Code: with either guard nothing comes along, without both the files do.

## What came out of it, and the test that guards it

| Found by | Wrong | Fix | Test |
|---|---|---|---|
| Codex | two settings files of an organization with one name: only one was checked | [57f6c51](../../../commit/57f6c51) | `test_settings_of_an_organization` |
| Codex | `.ENV` in `.gitignore` could count as `.env` | [57f6c51](../../../commit/57f6c51) | `test_gitignore` |
| Attacker 2 | hooks that add text were missing from the result | [aaf53e4](../../../commit/aaf53e4), [18e22fb](../../../commit/18e22fb) | `test_a_hook_that_can_add_text_stands_in_the_result` |
| Code reader | a closed pipe looked like a leak | [e8edc5c](../../../commit/e8edc5c) | `test_a_closed_pipe_is_not_the_status_of_a_leak` |

Take one of these fixes out of `envcheck` and its test fails. We tried each. They need no Claude Code:

```
python3 -I -m unittest discover -s tests -k test_gitignore
```

## Who decided
A lead agent gave out the work and chose what to fix and what only to say openly. Of Codex's five points two were fixed. Three were limits, and envcheck now names them.

The human, Jvc0n, set the direction. No agent may ever open a real `.env`. And output that read as if it were written for a critic went back, to be written for the person who runs it.

## What the agents got wrong
- They wrote that no similar tool existed. [agent-secrets](https://github.com/fullstack-school/agent-secrets) did, and a link to its article was already in our own notes.
- Rewriting the page, they lost the warning about MCP servers. Codex noticed.
- All Claude agents here are the same kind of model and can share a blind spot. That is why Codex was asked.
