# 2 weeks — log (newest at the top)

## 2026-12-17 09:50 — Standby B (updater on newmini)
- Updater now runs on newmini (scheduled task, Sonnet). New flags: `--print-prompt` (exact research prompt + lookback), `--findings FILE` (research result, checked by every gate), `--since` (override). A run that lists no sources searched fails and leaves the lookback alone. Commits c1aa884 and 603932f (pushed). Tests: `scripts/test_coverage.py` (7, offline).
- First real run on newmini with the research of 2026-12-17: 0 added, 1 to review (a Teslarati paraphrase of Musk's FSD v15 point-release timing; not live). Lookback set to 2026-11-17 first, then moved to 2026-12-17. Live site https://purple-daddy.github.io/two-weeks/ answered 200; nothing published.
- Laptop job confirmed OFF (among the 14 laptop jobs turned off on 12-07, confirmed by the laptop chat, 12-17). Scheduled task two-weeks-daily runs every day at 05:45.

## 2026-12-16 08:50 — Lane F9 (audit fix A9-15, Jay's yes 12-16)
- The daily job published any https page's "promise" once the quote's words appeared somewhere on it. Now it goes live alone only from a
  named news outlet or tesla.com (also after redirects, not their forum or contributor pages), with the quote word for word, 8+ words, a
  deadline in it, Musk or Tesla in or beside it, and the claim matching the page. The model's note is never published. Everything else waits
  in reference/review.json with the reason. 11 tests (tests/test_update_daily.py). Reviews: security + correctness, their points applied.
- Honest limit: a hostile page on a trusted outlet could still steer the model's wording. The laptop runs this job: it needs a git pull there.

## 2026-11-11 12:30 — Audit (read-only)
- Audit written to coordination/AUDIT-2026-11-11.md: daily updater failing nightly since 2026-10-25 (claude -p exits 1); site frozen at 37 promises; no other High/Med.

## 2026-10-23 04:23 — Standby 09 (daily updater + history backfill)
- Daily updater `scripts/update_daily.py` (claude -p, search+fetch only, empty cwd, API key refused; page quote re-fetched and checked; only high-confidence verified PROMISES go live, everything else to gitignored `reference/review.json`). Laptop launchd job `com.purpledaddy.twoweeks.updater`, 02:30 daily; logs `~/Library/Logs/TwoWeeksUpdater/`. First real dry run found 6 (5 verified).
- History backfill (2013-2016, 2020-2022, 2023-2026 researched by read-only subagents; `scripts/verify_backfill.py` checks every quote against the live page and needs a second source for the outcome): 7 items live (34 promises now), 22 in the review file (confidence medium or an outcome page that did not verify). 2017-2019 was not researched (the agent launch was refused by the safety check; not retried).
- New status "kept" (delivered on time). `src` field = a "source" link on each auto-added entry.

## 2026-10-23 04:00 — Standby 09 (build + publish)
- Built from the claude.ai artifact (K25cArtxd91fWoBzAe4N9Z): data moved to `data/*.json`, page to `site/template.html`, `scripts/build.py` makes
  `docs/index.html`. Fixes on the way: the phone layout was 1450 px wide (the nowrap Looks strip stretched the grid; `min-width:0`), stored look/tab
  values are validated, a strict CSP (one script pinned by SHA-256, no network except Google Fonts CSS), noscript note.
- Review (Sonnet, security + correctness): CSP/escaping clean. Fixed: Museum look's selected tab/chip were invisible; day counts now use calendar days
  (no noon/DST flip); a pending promise past its date counts as missed; "1 day" plural; Receipt label; real-date validation in build.py;
  controls no longer pinned on phones; three Sketchy "why" lines reworded to what could actually be sourced. Not done: self-hosting the fonts (visitors'
  IPs reach Google Fonts; low) and full tab keyboard navigation (BACKLOG).
- Tested in a browser at 375 and 720 px: no horizontal overflow on any of the 15 looks, both tabs, no JS errors.
