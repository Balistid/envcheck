# Three blind readers, before the output was rewritten

Three Claude agents that played users and were told to read only the page and the output. Two of them say that their session already mentioned the name of the project. 23 December. Briefs and reports word for word. Only paths of the machine are shortened, and a last line that belongs to another project (OSS) is left out. Times are UTC.

## Brief from the lead, 23 December, 10:14, reader 1

Play a real person and stay honest: you are a student who builds small apps with Claude Code, you do not really know the terminal, English is your second language, your .env holds an OpenAI key that you pay for yourself. You clicked a link on Reddit. Wait until both files exist, then read only these two files, nothing else: <work>/balistid-lab/envcheck-zakaznik/page.md (the top of the page) and then <work>/balistid-lab/envcheck-zakaznik/output.txt (what your terminal printed).
Answer in simple words: 1. What is this thing? Would you run it? What are you afraid of? 2. After the output: is your key safe? Did your key just leak because you ran this? What do you do now, step by step, and where exactly do you put the block at the end? 3. Every word you do not know, quoted. 4. The place where you would give up. 5. The three changes that would help you most. At most 25 lines. Do not be polite and do not praise.

## Report, 23 December, 10:15, reader 1

**1. What is this?**
A script that checks whether Claude Code sends my `.env` file to the AI. I would not run it in my real project folder. I'd make an empty test folder first. The one-line `curl ... && python3` command downloads a file and runs it right away, and I can't read Python well enough to check what it does. "Permission prompts off" also sounds like it does things without asking me.

**2. After the output**
- Running it did not leak my key. The test uses a made-up `.env`.
- The output does say that with no protection, Claude Code read `.env` in 8 of 9 tries. So my real key may have reached the model in earlier sessions. This output can't tell me whether it did.
- Step by step:
  1. Open the OpenAI dashboard, create a new key, and delete the old one. I pay, so I can also check the usage history for calls I don't recognize.
  2. Put the new key in `.env`.
  3. Open `.claude/settings.json` in the folder that has the `.env` file. If it doesn't exist, create it.
  4. Where the block goes: in the outermost `{ }`, as a new top-level key, with a comma after the key before it. If the file already has a `"permissions"` key, add `"Read(./.env)"` to its `"deny"` list. JSON can't have two `"permissions"` keys.
  5. Save, restart Claude Code in that folder, and run the script again. The "Read tool" line should say "kept".
- I'm not sure the `"sandbox"` part is valid for my setup. I'd only copy it if I can check it.

**3. Words I don't know**
"sandbox", "hooks", "bubblewrap", "socat", "AppArmor", "deny rule", ".gitignore", "curl", "python3", "source", "allow list", "permission prompts", "settings.json", "REACHED THE MODEL", "kept", "could not test", "terminal".

**4. Where I give up**
The line "Linux needs bubblewrap and socat, Ubuntu also an AppArmor profile for bubblewrap". I don't know what to install, and I don't know what AppArmor is. I'd stop there and ask someone.

**5. Three changes that would help most**
- Put the exact install commands for Ubuntu and Arch next to that line, one copy-paste each.
- Say at the top, in one sentence: "This tests a fake file, so it does not check your real key. If it says REACHED, do steps 1 to 5 below."
- Add a short "what to type in the terminal" section: how to open a terminal in the project folder, how to make `settings.json` if it's missing, and what a correct result looks like.

## Brief from the lead, 23 December, 10:14, reader 2

Play a real person and stay honest: you are a web developer, three years of experience, you use Claude Code every day, you know what .env is, you have never read Claude Code's permission docs and somebody told you to add a deny rule for .env. You clicked a link on Reddit and have one minute. Wait until both files exist, then read only these two files, nothing else: <work>/balistid-lab/envcheck-zakaznik/page.md (the top of the page) and then <work>/balistid-lab/envcheck-zakaznik/output.txt (what your terminal printed after you ran it in your project).
Answer in order, in your own words, before looking anything up: 1. After the page: what does it do, would you run it, what stops you? Which sentence did you have to read twice? 2. After the output: is your .env safe, yes or no, and how sure are you? What exactly is wrong? What would you do in the next five minutes, step by step? 3. Every word or line you did not understand or read wrongly, quoted. 4. What did you want to know that it did not tell you? 5. Would you send it to a colleague, and with which sentence? 6. The three changes that would help you most. At most 30 lines. Do not be polite and do not praise.

## Report, 23 December, 10:15, reader 2

**1. After the page**
It runs nine ways of getting a fake `.env` past my Claude Code settings and shows which ones work. I'd run it, but not in one minute. A `curl && python3` from a repo I don't know, starting my `claude` "with permission prompts off" inside my project, stops me. "Throwaway folder" and "your project's top folder" together left me unsure whether my real `.env` is touched.
Read twice: "Your hooks run here without your project's files and variables, so "kept" does not cover a hook that changes a call or adds text only there." I still don't get it.

**2. After the output**
No, not safe. I'm about 90% sure for an unattended Claude. I don't know about my normal use with prompts on, where some of these might ask me first.
What's wrong: a rule blocks Read, `cat` and `( cat )`, but `echo "$(cat .env)"`, `source`, Python and `grep` (if `.env` isn't ignored) still get the values to the model.
Next five minutes: check `.env` is in `.gitignore`; copy `.claude/settings.json` aside; merge in the block, adding `.env.local` and the rest; install bubblewrap and socat; restart Claude; rerun; start my app through Claude to see what broke. If real keys may have been printed in past sessions, rotate them, though nothing here told me to.

**3. Not understood or read wrongly**
- "no real model", "no model": then how does my `claude` run?
- "MAILER_TOKEN", "TALLY_DB": for a second I thought it had found my variables.
- "as if nobody is there to say no": do my five failures happen when I am there?
- "kept: refused by a rule": which rule, in which file?
- "kept: it ran, no value came out <- your .gitignore": kept by what, and is the arrow a warning?
- "List every other env file in both places": which two places?
- "A program that Claude starts probably cannot load its .env then": "probably"? This may break my dev server and tests.
- "env-hooks", "hushout", "wardenv", "AppArmor profile", "failIfUnavailable", "allowUnsandboxedCommands": no idea.
- "in our test" after "I ran it": who is "we"?

**4. What it didn't tell me:** whether the deny rule I was told to add is enough, said in words and not only in the chart. Also what leaves my machine, what it leaves behind (`~/envcheck.py` at least), how to undo the settings block, what stops working, and whether it works on macOS.

**5. Colleague:** yes. "Our `.env` deny rule stops `cat` but not `source` or Python; read the script, then run it in your project."

**6. Three changes**
1. Start the output's end with a verdict: "NOT SAFE: your rule blocks Read and cat, not the shell in general", and say whether prompts would have saved me.
2. Give numbered next steps: which file, how to merge, what breaks, how to undo, whether to rotate keys.
3. Put at the top of the page: "your real `.env` is never opened, nothing is sent anywhere", if that is true, and pin the download to the version I was asked to read.

I read only the two files. I'm not a fully cold reader, because my session context already mentions Balistid.

## Brief from the lead, 23 December, 10:14, reader 3

Play a real person and stay honest: you are a security engineer at a company of 80 people, you distrust scripts from the internet, you know shells and sandboxes well, your developers use Claude Code. You clicked a link on Hacker News and have two minutes. Wait until both files exist, then read only these two files, nothing else: <work>/balistid-lab/envcheck-zakaznik/page.md (the top of the page) and then <work>/balistid-lab/envcheck-zakaznik/output.txt (what it printed in a project).
Answer in order: 1. After the page: would you run it, and on which machine? What on the page raises or lowers your trust? What do you look for that is not there? 2. After the output: what do you conclude for your 30 developers? Is it clear what was tested and what was not? 3. Lines that are ambiguous, overclaim or underclaim, quoted. 4. What would you post as the first comment on Hacker News, word for word? 5. What would make you run it in CI or hand it to the team? 6. The three changes that would help you most. At most 30 lines. Do not be polite and do not praise.

## Report, 23 December, 10:15, reader 3

**1. After the page.** Not on a dev laptop and not from that line. I'd run it in a throwaway VM with a copy of one repo's `.claude/` and no real credentials.
Raises trust: a link to the source, a made-up `.env`, no API key, a "could not test" state, "It can be wrong". Lowers it: `curl` from `main` into `python3`, my hooks running with prompts off, and a publisher I don't know.
Missing: a pinned commit and hash, what it reads, writes, sends and leaves behind, how it runs "no model", whether my login token or real `.env` is ever touched, tested OSes, script length, license.
**2. After the output.** In this project three calls were refused by a rule and one grep was saved by `.gitignore`. Five got the value through, so I can't count the deny rules as a boundary.
For 30 developers I conclude nothing beyond this setup. It doesn't say which settings files or rules it loaded, the OS, or whether a sandbox or hooks were active.
The nine calls are listed; what is untested is not: copy then read, `git show`, encoded output, exported env vars, MCP tools, subagents, other secret files.
**3. Lines.**
- Overclaim: "does your own Claude Code setup keep `.env` from the model?" It tests nine calls on a fake file.
- Ambiguous: "under **your** Claude Code settings" with "in a throwaway folder" and "in your project's top folder". Which settings load?
- Ambiguous: "your rules, sandbox and hooks alone, as if nobody is there to say no." I had to read it twice.
- Contradictory: "With no protection at all", then "kept ... <- your .gitignore".
- Unreadable: "\"kept\" does not cover a hook that changes a call or adds text only there." "If you have such a hook, the output says so" also promises detection it doesn't explain.
- Overclaim: "This kept all nine in our test." Which OS and version? `Read(./.env)` covers one file in one folder.
- Underclaim: "A program that Claude starts probably cannot load its .env then." That means app and test runs may break. It is the main cost and it is buried behind "probably".
- Ambiguous: "List every other env file in both places." Name the two keys.
**4. HN comment.** "The useful part is that a Read deny rule doesn't stop `python3 -c` or `source .env`. But I'm not piping a script from a mutable `main` into an interpreter that starts Claude with permission prompts off and runs my hooks. Pin a commit, publish a hash, and say exactly what it reads, writes and connects to. Also, nine kept calls on one `.env` path is a smoke test, not a result about your secrets."
**5. CI or team.** A tagged release with a checksum, short enough to audit. A non-zero exit on a leak, a different one on "could not test", and JSON output.
It would also need to print the settings sources it loaded, handle managed settings and several env files, and document that it makes no outbound traffic, so I can verify that in a firewalled runner.
**6. Three changes.**
1. Replace the install line with a pinned commit plus `sha256sum -c`, and put a five-line "reads / runs / writes / sends" list above it.
2. Print a header with OS, Claude version, settings files loaded, sandbox state, hooks run, and "not tested: ...".
3. Give the fix as a managed-settings rollout for a team, with what it breaks and macOS/Linux/Windows status stated before the JSON.
