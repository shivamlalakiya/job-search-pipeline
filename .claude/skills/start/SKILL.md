---
name: start
description: Full daily run for one profile, triggered when the user types "start - <name>" (for example "start - neha"). Scouts new roles at 24h, 48h, then 72h, then 72h with expanded titles, applies to every one, emails a named human per submission, and sends the follow-ups owed from earlier runs.
---

Argument: the profile name (case-insensitive, matched against `profiles/`). The whole run is unattended in the sense of CLAUDE.md Priority 1: do not stop between tiers to ask, do not end the turn while a tier is still running.

## 0. Profile

- `python3 jobs.py profile` prints the active one. If it is not the named person, run `python3 jobs.py profile <Name>` and continue: `run_bulk.py` starts each browser session from `.mcp.json` fresh, so no restart is needed for this path. Do not drive the browser from this thread.
- Read `profiles/<Name>/scout_tiers.txt`. Missing: stop and ask the user for that person's core and expanded titles, write the file, then go on. Never borrow another profile's titles.

## 1. Follow-ups and bounces from previous runs

`run_bulk.py` already runs `bounces.py --retry` then `bounces.py followup` (both with `--send` only when `<profile>/autosend` exists) at start and every 5 submissions. Nothing to do here unless the profile has no `autosend` file: then run `python3 outreach/bounces.py followup` and show the user the drafts, since sending needs their yes.

## 2. Tiers

`scout_tiers.txt` holds one tier per line, `<days> | <keyword>; <keyword>; ...`, worked top to bottom. For each line:

1. Scout, adding the shortlist to the tracker (scout drops anything already tracked, so overlap between tiers costs nothing):

       python3 scout.py "<keyword>" "<keyword>" ... --days <days> --track

   Run it in the background (it hits the network per posting) and wait for the completion notice.
2. Apply, email, follow up: `python3 run_bulk.py` in the background. It resolves, tailors, applies, spawns one outreach session per submission and runs the mail check. Wait for its exit notice; do not poll.
3. Report the tier in two lines: shortlisted, submitted, emailed, skipped (from the tail of `<profile>/bulk_runs.log` and `python3 jobs.py queue`). Then start the next tier in the same turn.

If a tier shortlists nothing, go straight to the next. A `run_bulk.py` that exits with an error (browser busy, `.bulk-run` present) is reported with its exact last line and the run stops there; that one needs the user.

## 3. Wrap

After the last tier: `python3 jobs.py gaps` (submitted with no outreach) and `python3 jobs.py queue` (what is left, mostly account walls and REDO skips). Report totals for the whole run in a few lines and list anything that needs a human: account walls (`python3 jobs.py parked --live`), REDO captcha/code skips (offer `python3 run_bulk.py --attended`), held email drafts.
