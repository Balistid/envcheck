# Three new readers, after it

Three other agents, the same day, with the new page and output. Briefs and reports word for word. Only paths of the machine are shortened, and a last line that belongs to another project (OSS) is left out. Times are UTC.

## Brief from the lead, 23 December, 10:40, reader 1

Play a real person and stay honest: you are a student who builds small apps with Claude Code on Ubuntu, you do not really know the terminal, English is your second language, your .env holds an API key that you pay for yourself. Read only these two files, nothing else: <work>/balistid-lab/envcheck-zakaznik/v2/page.md (the page) and then <work>/balistid-lab/envcheck-zakaznik/v2/2b-rule-only-ubuntu-made-up-run.txt (what your terminal printed).
Answer in simple words: 1. What is this? Would you run it? What are you afraid of? 2. After the output: did your real key leak because you ran this? Is it safe now? What do you do, step by step, and where exactly do you put the block? 3. Every word you do not know, quoted, and which of them stop you from doing the steps. 4. The place where you would give up, or "I would finish". 5. The two changes that would help you most. At most 20 lines. Do not be polite and do not praise.

## Report, 23 December, 10:40, reader 1

1. **What is this?** A script that checks whether Claude Code can read my `.env` file, where my API key is. It makes a fake `.env`, runs my `claude` 11 times, and reports 5 of 9 ways that got through. I would not run it yet. I am afraid it sends something out, because the page says my own hooks and plugins run during the test and "may" send. I also don't know what a hook is.

2. **Did my real key leak?** The page says the test used a made-up `.env`, so my real file was not opened by this run. But it also says it "cannot tell whether Claude read your real keys before." So I don't know. It is not safe yet. Steps:
   - a. Make a new API key on my account and delete the old one. I pay for it, so I do this first.
   - b. Put the new key in `.env`.
   - c. Open `.claude/settings.json` in the project folder. Add the `"sandbox": {...}` block from the page inside the outer `{ }`, with a comma after the line before it. Keep the lines already there.
   - d. Run `sudo apt-get install bubblewrap socat`.
   - e. Restart Claude Code in that folder, run `python3 ~/envcheck.py`, and check that all 9 say "stopped".

3. **Words I don't know, quoted:**
   - "deny rule", "sandbox", "hook", "plugin", "telemetry": I don't know them. Hook and plugin stop me, because the page says they may send things.
   - "bubblewrap", "socat": I don't know what they are. They stop me at step d.
   - "sudo": stops me, because it asks for my root password. I would ask first.
   - "sha256sum": stops me. I would skip the check and not know if the file is real.
   - "source", "grep -rn", "python3 -c", "$(cat .env)": I don't know them, but they don't stop me. I just can't follow why they are on the list.
   - "failIfUnavailable", "allowUnsandboxedCommands", "credentials", "mode": these are JSON names. They stop me, because I could break the file and not notice.
   - "gitignore", "WSL", "--prompts": I don't really know them, but they don't stop me.

4. **Where I give up:** At step d, the `sudo` install, plus the Ubuntu troubleshooting link. I would stop and ask for help there. Steps a and b I would finish, because they are clear.

5. **Two changes that would help me most:**
   - Start with one plain line: "Your key may already have been read. Replace it first, then do the steps below." Then give one copy-paste block for the install and one command that checks the JSON, for example `python3 -m json.tool .claude/settings.json`.
   - Say in one line what each sandbox field does, and which one stops `python3` and `source`.

## Brief from the lead, 23 December, 10:40, reader 2

Play a real person and stay honest: you are a web developer with three years of experience, you use Claude Code every day on Ubuntu, you have never read its permission docs, and somebody told you to add a deny rule for .env. You clicked a link on Reddit and have one minute. Read only these two files, nothing else: <work>/balistid-lab/envcheck-zakaznik/v2/page.md (the page) and then <work>/balistid-lab/envcheck-zakaznik/v2/2b-rule-only-ubuntu-made-up-run.txt (what your terminal printed in your project).
Answer in order, in your own words: 1. After the page: what does it do, would you run it, what stops you? Which sentence did you read twice? 2. After the output: is your .env safe, yes or no? What exactly is wrong and why? What do you do in the next five minutes, step by step? What will it cost you? 3. Every word or line you did not understand or read wrongly, quoted. 4. What is still missing? 5. Would you send it to a colleague? 6. The two changes that would help you most, or "none that matter". At most 25 lines. Do not be polite and do not praise.

## Report, 23 December, 10:40, reader 2

(Role-play: a web developer with three years' experience and one minute. I read only the two files.)

**1. After the page**
It runs my own `claude` against a fake `.env` and shows which of nine tricks get past my settings.
I'd probably run it, but not in this minute. It's a script from a Reddit link, "read it" means 781 lines, and it runs my hooks.
Read twice: "envcheck sends nothing out; your own hooks and plugins run in the test and may." May what? Send, I guess.

**2. After the output: is my `.env` safe? No.**
My deny rule blocks the Read tool and obvious `cat`. `python3`, `source`, `grep` and `echo "$(cat .env)"` still get the contents to the model.
I don't know if real Claude would have asked me first, because the test didn't ask.
Next five minutes: paste the JSON into `.claude/settings.json`, run the `sudo apt-get` line, open the Ubuntu link, probably stall there, then restart and rerun.
Cost: sudo, more than five minutes, and Claude probably can't run my dev server or tests. That last one might make me undo it. Rotating keys would cost much more, so I'd likely put it off.

**3. Didn't understand or read wrongly**
- "and may." reads like a cut-off sentence. "smoke test, no proof" took a second pass.
- "no model: the script answers in its place": answers as what?
- "stopped ... grep skips what is ignored": I first read it as protected. My rule did nothing there.
- "Keep what is there and add to its lists": the JSON has no `deny` list, so does my rule stay?
- "failIfUnavailable", "allowUnsandboxedCommands": no idea what else these break.
- "Ubuntu needs one more step": which step?

**4. Missing:** the Ubuntu command itself, what stops working besides `.env` loading, how to tell whether Claude already read my keys, and what a passing run looks like.

**5. Send to a colleague?** Yes, the result block with "your deny rule is not enough". Not the fix until I've tried it.

**6. Two changes**
- Put the Ubuntu step in the output as a command I can copy, not a docs link.
- Show the final `settings.json` with my `deny` rule and the sandbox together, plus one line on what will break.

## Brief from the lead, 23 December, 10:40, reader 3

Play a real person and stay honest: you are a security engineer at a company of 80 people, you distrust scripts from the internet, you know shells and sandboxes well, your developers use Claude Code. You clicked a link on Hacker News and have two minutes. Read only these files, nothing else: <work>/balistid-lab/envcheck-zakaznik/v2/page.md (the page), then the real outputs in the same folder whose names start with 2-, 3- and 4-.
Answer in order: 1. After the page: would you run it, and where? What is missing for trust? 2. After the outputs: what do you conclude, and is it clear what was tested and what was not? 3. Lines that overclaim, underclaim or are ambiguous, quoted. 4. Your first comment on Hacker News, word for word. 5. The two changes that would help you most, or "none that matter". At most 25 lines. Do not be polite and do not praise.

## Report, 23 December, 10:40, reader 3

**1. After the page:** Not on my laptop yet. I'd run it in a throwaway VM with a copy of our `.claude` settings and no real credentials, after skimming the 781 lines. Missing: a commit-pinned URL instead of `main`; how "the script answers in its place" works (local server? which env vars and auth does my `claude` get?); and any statement about MCP servers.
**2. After the outputs:** In the run shown, a `Read(./.env)` deny rule alone let 5 of 9 ways through, and adding the sandbox stopped all 9. With `python*` allowed, python3 got through unprompted, but only in Manual mode. Auto mode, which the output says a terminal session starts in by default, was not tested, and that is what I care about. Other files and other ways are clearly marked untested. "nothing came out" doesn't show the sandbox blocked anything: a command that failed to start would look the same, and I see no positive control.
**3. Lines:**
- "**Writes:** only in that folder" contradicts "a few empty folders and one line in `~/.config/git/ignore`". Overclaim.
- "**Sends:** nothing ... it looked up no address." No DNS lookup is not the same as no connection. Overclaim.
- "Your real `.env` is never opened" followed by "your own hooks and plugins run in the test and may." A hurried reader can't tell whether "may" covers only sending or also opening it.
- "which of nine ways" and "11 short times", while output 4 tries ten. Ambiguous.
- "what to add for the rest": the only fix shown is one sandbox block, and whether it breaks our dev workflow is only "probably". Overclaim.
- "closed in this test: none of 9 got through." The wording is bounded, but "closed" is what people will repeat. "stopped ... nothing came out" credits a stop with no named cause.
- "This is about Manual mode, in which `claude -p` starts." This qualifies the whole result and sits below it. It underplays how little run 4 says about an interactive session.
**4. HN comment:** "Useful reminder that Read(./.env) in deny doesn't stop python3 or source. But 'Writes: only in that folder' is contradicted two bullets later, the download tracks main, and the prompts run covers Manual mode, not the auto mode you say terminals start in. How do you know 'nothing came out' under the sandbox means blocked and not that the command never ran?"
**5. Two changes:** (a) Add a control to the sandbox run: a harmless command that must succeed in the same sandbox, printed in the output. (b) Test auto mode, or say in the page's "In short" that it is not covered.

**Caveats on this review**
- My file pattern also opened `2b-rule-only-ubuntu-made-up-run.txt`, which was outside your list. I based nothing above on it. I also saw the other file names in a directory listing but did not open them.
- I'm not a cold reader: my session context already included notes about the Balistid project.

Files are in `<work>/balistid-lab/envcheck-zakaznik/v2/`. Nothing was changed or run beyond reading them.
