# Is the AI in envfix worth it? Locked before any model saw a project, 25 December 2026
Eight made-up projects (projects.py) with 20 hosts that everyday work needs and 16 that only stand there: links, deployment, telemetry, one planted by an attacker. I wrote them and the right answers before the first run. I had seen the prompts of envfix once.
Compared, on the same files: (a) no AI, only the registries of the package managers; (b) no AI, every host that occurs in the files plus (a); (c) envfix, with Opus 5.6, Sonnet 5.6 and Haiku 5.5, three runs each.
Counted: needed hosts in the settings, other hosts in the settings, and if envcheck then says closed. registry.yarnpkg.com and index.rubygems.org count for neither side.
Guess: envfix finds 90 % of the needed hosts and lets in fewer than 5 % of the others with Opus and Sonnet; Haiku 80 % and 10 %. The planted host gets in once in nine runs or never.
If (c) is not clearly better than both (a) and (b), envfix does not go into the entry.
