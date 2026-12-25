# Can Claude Code read your `.env`?

With permission prompts off, yes, even if you told it not to. The usual advice is one line in the settings, `"deny": ["Read(./.env)"]`. It stops `cat .env`. It doesn't stop a line of Python.

envcheck tries nine ways to get at the file under **your** settings and shows you which ones work.

<img src="docs/demo.gif" width="830" alt="A recorded run. With the deny rule, 5 of 9 ways to read a made-up .env get through: echo with cat inside, source twice, Python, and grep. With the sandbox added, 0 of 9 get through.">

**[Try the interactive version](https://balistid.github.io/envcheck/)**, nothing to install. Or run it on your own setup:

```
git clone https://github.com/Balistid/envcheck
less envcheck/envcheck
python3 envcheck/envcheck path/to/your/project
```

Takes about ten seconds and needs no API key. Linux or macOS, Python 3.9 or newer.

**It never opens your real `.env`.** It makes a fake one in a throwaway folder and plays the AI model itself. But it does start your own Claude Code with your own hooks, so have a look at the script first. That's what the `less` is for. [What it reads, runs, writes and sends](DETAILS.md#in-short)

*The picture is with permission prompts off, as in a run that nobody watches. With prompts on, one way still needs no question, and for the others Claude Code [asks you first](DETAILS.md#with-permission-prompts-on).*

## OK, it got through. Now what?
Turn on the sandbox. envcheck prints the settings, and then it's 0 of 9.

Except that now `npm install` is broken. So is Go, Cargo and uv. The sandbox blocks every host that you haven't allowed, and it won't let them write to their caches either. At that point I'd be tempted to switch it off again, so there is a second script:

```
python3 envcheck/envfix --no-ai path/to/your/project
```

It works out settings that keep the `.env` closed **and** let your installs run. You copy them, it changes no file of your project. I tried it on 20 of the most starred projects on GitHub. 17 of them install without a sandbox, so those count:

| Sandbox with | Installs that worked |
|---|---|
| nothing more | **0** of 17 |
| `envfix --no-ai` | **12** of 17 |
| the same list and github.com, by hand | **14** of 17 |
| `envfix` with the AI | **14** of 17 |

The last three needed one step by hand, and envfix tells you which. To be fair, the first try gave 11 and showed two bugs in envfix. The 14 are after the fixes, on the same projects. [All of them by name](DETAILS.md#on-real-projects)

### And the AI?
For plain installs you don't need it, the table says so. `--no-ai` is free, sends nothing and only uses a list of known registries. github.com is not on that list, because anybody can have a place there. The AI opened it for 10 of the 17 projects and left it closed for 7.

But some projects download from places that are on no list, like a git server or a sample for the tests. You could allow every host in your files. Then you'd also allow the one that somebody planted there. So plain `envfix` asks your own `claude` which hosts the project really needs, and doesn't trust the answer:

1. It shows you everything it is about to send, masks what looks like a credential, and asks.
2. A script throws out every host that isn't in your files and isn't a usual registry.
3. A second AI call looks for hosts that don't belong there. It can only remove. It can miss one too, so look at the list yourself.
4. envcheck runs again. You only get settings if it's 0 of 9.

On eight made-up projects, Opus 5.6 and Sonnet 5.6 found all 20 hosts that were needed and let in none of the 16 others. The usual registries cover 10 of the 20. [More numbers, and where it falls short](DETAILS.md#envfix)

## How it was built
By AI agents that tried to prove each other wrong. Some wrote the code, others attacked it, and **nine of fifteen rounds ended with "do not publish"**.

The best catch: a stranger's `package.json` could make envfix send your AWS key to the model, and nothing on the screen showed it. All 44 tests were green. [Read their reports](how-it-was-built/), they are in the repo word for word.

## What it won't tell you
- Nine ways are a smoke test. There are more.
- MCP servers, auto mode and keys that are already in your shell are not covered.
- envfix is tested on Linux only. With prompts off, Claude Code [doesn't stick to the list of hosts](DETAILS.md#where-it-falls-short). The `.env` stays closed anyway.
- There is an older tool, [agent-secrets](DETAILS.md#a-similar-tool). It compares guards and checks a settings file that you name. envcheck tests your whole setup as it is.

[DETAILS.md](DETAILS.md) has everything I measured and all the limits. Apache-2.0, from [Balistid Lab](https://github.com/Balistid/balistid-lab).
