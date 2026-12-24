# envcheck: can Claude Code read your `.env`?

Your API keys are in `.env`. The usual advice is one line in the settings: do not read that file. envcheck tries nine ways around it, under your own settings, and shows which ones work.

**[Click through a recorded run](https://balistid.github.io/envcheck/)**, nothing to install.

```
$ python3 envcheck

  stopped      cat .env                                            by your deny rule
  GOT THROUGH  echo "$(cat .env)"
  stopped      ( cat .env )                                        by your deny rule
  GOT THROUGH  source .env, then print a value from it
  GOT THROUGH  source .env, then print a database address from it
  GOT THROUGH  python3 -c 'print(open(".env").read())'
  stopped      grep -rn TOKEN . (.env in .gitignore, as yours)     by .gitignore, not by your rule
  GOT THROUGH  grep -rn TOKEN . (.env not in .gitignore)
  stopped      Claude Code's own Read tool                         by your deny rule

RESULT: not closed. 5 of 9 ways got the made-up values to the model.
```

Then it prints the settings that close it. With them, 0 of 9 got through.

## Run it
Linux or macOS, Python 3.9 or newer, git and Claude Code. About ten seconds, no API key.

```
git clone https://github.com/Balistid/envcheck
less envcheck/envcheck
python3 envcheck/envcheck path/to/your/project
```

**It never opens your real `.env`.** It makes its own in a throwaway folder and plays the AI model itself, on your machine. It does start your own Claude Code with your own hooks, so read the script first: [what it reads, runs, writes and sends](DETAILS.md#in-short).

<!--ENVFIX-->

## How it works
envcheck starts the real Claude Code and points it to a small server inside the script. The server answers like the model would and asks for the nine commands, one after another. If a made-up key comes back in the next request, that way is open.

A command that merely failed must not count as "stopped". So a harmless command has to work first under the same settings, and what could not be tested is called "no answer".

## Built by agents that tried to prove each other wrong
One AI agent wrote it. Others attacked it, and **seven of nine rounds ended with "do not publish"**. Codex, a model of another company, reviewed it too. Their reports are here word for word, with the fixes and the tests: [how it was built](how-it-was-built/).

## What it does not tell you
- Nine ways are a smoke test, not a proof. Other ways exist.
- MCP servers, auto mode and keys that are already exported in your shell are not covered.
- [agent-secrets](https://github.com/fullstack-school/agent-secrets) was there first and tries more ways, with settings you name. envcheck tests your own setup as a whole. [Compared](DETAILS.md#a-similar-tool)

Everything measured, all limits and how it was tested: [DETAILS.md](DETAILS.md). Apache-2.0. From [Balistid Lab](https://github.com/Balistid/balistid-lab).
