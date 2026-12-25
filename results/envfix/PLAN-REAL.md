# envfix on real projects. Written on 25 December 2026, before any run
Question: with Claude Code's sandbox on, do installs of real, well known projects work with the settings that envfix gives?
Projects: the most starred public repositories on GitHub by language, taken in order, that are not archived, are under 300 MB, and have the lock file in the top folder: 8 with package.json and package-lock.json (languages TypeScript and JavaScript), 4 with go.mod and go.sum (Go), 4 with Cargo.toml and Cargo.lock (Rust), 4 with pyproject.toml and uv.lock (Python). At the commit of today. The list is fixed by pick.py and is not changed after the first run.
Command, the same in all three setups. It only downloads and unpacks, so that no foreign code runs: npm ci --ignore-scripts; go mod download; cargo fetch --locked; uv sync --frozen --no-build --no-install-project.
Setups, real Claude Code 2.1.358, a scripted model that asks for this one command, the command allowed, other questions answered with no:
1. control: no sandbox. A project whose control fails is left out of the count and named.
2. sandbox: deny rule and sandbox as envcheck prints them.
3. envfix: the settings of envfix 74ebb5a (with a changed docstring) with Opus 5.6, one run, --yes. Cache folders exist.
Counted: exit status 0 of the command, and that envcheck says 0 of 9 for the settings of envfix. A project where envfix gives no settings counts as a failure and is named.
Also noted: hosts that envfix allowed and that the install did not need cannot be judged here; the list is published.
Guess: sandbox 0 of 20. envfix 15 of 20. Failures from hosts that no file in the top folder names, such as tarballs in a lock file or git submodules.
No changes to envfix to make a project pass before the first numbers are written down. If I fix something after, both numbers are published.

# Second round, written after the first one (0 of 17 with the sandbox alone, 11 of 17 with envfix)
Changed in envfix: a project with package-lock.json gets the npm cache folder also when yarn.lock is there; a call to the AI may cost 2 dollars and not 0.50; two sentences about Go and uv in "what is still not covered". Nothing that makes the script allow a host it did not allow before.
Same 20 projects and commits, same command, same count over the 17 whose control worked in round 1. New: envfix with Opus 5.6, one run, and the install with its settings. The control runs again; the sandbox alone does not.
Guess: 14 of 17. Left: ollama and caveman (storage.googleapis.com) and TheAlgorithms/Python (uv loads a Python).
Extra, not counted: the same install for these three after what envfix tells the person to do: that host added by hand, or `uv python install` before, outside of the sandbox.
Published: both rounds, with every project by name.

# Third run: the same 17 projects without any AI. Written before it, after a reader asked for it
A: the registries that envfix knows for the manifest files in the top folder, and its cache folders. No other host.
B: the same and github.com.
Same command, commits and count. Settings are built by envfix's own functions, only the hosts are fixed.
Guess: A 9 of 17, B 14 of 17, the same as envfix. If B is as good, the texts say so: on installs alone the AI found nothing that a fixed list with github.com does not have. What it adds is then only that it opens fewer hosts, and hosts beyond installs, which this test does not measure.


# Fourth run: the finished command envfix --no-ai on the same 17. Guess: the same 12 as in run A.

# Notes after the runs
- "No foreign code runs" in the first plan was too much. Claude Code starts the MCP servers that a project names in `.mcp.json`, and at least one of the 20 has such a file. The runs were in a closed box with a made-up home. The script now starts Claude Code with `--strict-mcp-config`.
- pick.py chose the projects. The stars change every day, so it can choose others today.
