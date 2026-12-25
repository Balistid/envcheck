# After the lock, 25 December, 02:43 (31 of 72 runs done)
Nothing in PLAN.md or projects.py was changed. Gaps in my own answers, found by real installs and requests:
- php-blog: Composer also downloads from api.github.com and codeload.github.com. They stand in no file. The answers do not have them.
- Downloads that redirect to another host: see the end of this file.
So "needed hosts found" means: of the hosts that the project's files name or its package managers are known for. It does not mean that the install works.
The runs use envfix 9b306a7. A later version adds cache folders; the choice of hosts is the same code.

## Redirects, checked with curl on 25 December, 02:43
- huggingface.co (a model file) goes on to us.aws.cdn.hf.co
- download.pytorch.org links its wheels on download-r2.pytorch.org
- services.gradle.org goes on to release-assets.githubusercontent.com
- index.crates.io and static.crates.io answer themselves
None of the three targets stands in the made-up projects, so neither envfix nor my answers name them. Claude Code names such a host when it stops it, and a person adds it.
