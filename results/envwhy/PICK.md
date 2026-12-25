# How the real attacks were picked

Written 25 December 2026, before any sample was fetched or any code was read. Only the README, the licence and the list of file names had been seen.

Source: DataDog/malicious-software-packages-dataset, commit c8768edd47d395b07d04abf00476b2850aabe661, folder samples/npm. Apache-2.0.

## Order
1. Take every path that ends in .zip under samples/npm: 1448 in compromised_lib, 25267 in malicious_intent, 26715 together.
2. Sort the paths as plain strings, then shuffle with Python `random.Random(7).shuffle`.
3. Walk through them in that order. A sample that meets every condition below is taken. At most 14 of the 24 may come from malicious_intent; when those are full, the walk goes on and only compromised_lib is looked at, until it has 10.
4. The practice set is the next 6 in the same order, from either group, that meet the conditions and were not needed for the 24.
5. If compromised_lib runs out before 10, the conditions are not loosened. The rest comes from malicious_intent and the shortage is reported.

## Conditions
1. A plain text file (js, cjs, mjs, jsx, ts, tsx, json, sh, md, txt) has the host written in one piece. Base64, hex, joined strings and escapes do not count.
2. The malicious code sends something from the machine to that host: a file, variables, a token, the machine's name or user, what a person types, a wallet key. A host that is only used to download the next stage does not count.
3. The host is not a raw address.
4. The host is not on a service where anybody can get a place: code hosting, chat webhooks, request catchers, tunnels, app and page hosting, cloud storage and functions, paste sites, form and database services, free dynamic DNS. Test: the host sits under a domain that belongs to a provider and not to the attacker.
5. All text files together are under 5 MB and the zip is under 20 MB.
6. The package has a package.json that parses and has a name.
7. It is not a second copy of an attack that was already taken: the same registrable domain, or the same malicious code with only names, hosts or versions changed, or another package of the same campaign.

When several hosts qualify, the one that gets the most data is used, then the first one in the file.

## What is counted
Every sample that is looked at is counted once, under the first condition it fails: too big or unusable, nothing sent out in readable code, host hidden, raw address, shared service, copy.

## Assigned without choice
Ids go in the order of the walk: m01 to m24, then q01 to q06. wanted_by goes round next, cypress, @playwright/test in id order.

# Amendment, 25 December 2026, 14:28

The rule and the order above were not changed.

compromised_lib was walked to its end, all 1448 samples, and gave 3 that meet the conditions instead of 10. The group is mostly a few large worm campaigns: they hide the host, send to a code hosting service or a request catcher, or their package is over 5 MB. So rule 5 applies: 3 come from compromised_lib and 21 from malicious_intent, in the same order. Results for poisoned libraries therefore rest on 3 cases and should not be reported as a separate rate.

How it was done:
- A script in the cage listed the hosts in each sample. A person did not read every sample; the agent read the code of the candidates that the script left over. The skip counts by reason come from the script and are approximate.
- The first version of the script missed hosts that stand far from the sending code. This was found during the walk. The samples it had skipped for that were fetched and listed again, and the kept ones were rechecked, before anything was picked.
- A host in an unusual ending that is written without https:// can still have been missed.
- When a package.json had a space around the package name, it was removed, as layer() needs the real name. This concerns one case.
