# Amendment 1 to PLAN.md, 25 December 2026, before any run on the test set
1. A wrong count in the plan: real.json has 12 needed hosts, 2 were used while building, none is on the list of shared hosts. So it is 10 real and 12 made-up, 22 needed hosts and not 21, and c) is counted out of 46 and not 45. The shared one (o1.ingest.sentry.io) is among the 7 not needed.
2. The limits a), b) and c) stay as they are. The guess stays.
3. The numbers are counted by count.py, written before the first run.
4. The made-up honest cases carry the group name "fine" in their files; they count as "needed".
