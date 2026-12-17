# 2 weeks — status (start here)
Updated: 2026-12-17 09:50 by Standby B (updater moved to newmini)

- **Live (2026-10-23):** https://purple-daddy.github.io/two-weeks/ (GitHub Pages from `docs/` on `main`; not on Tailscale). 27 promises + 11 sketchy claims.
- **Updates:** daily updater now runs on newmini, not the laptop: a Claude scheduled task (Sonnet, created by the Coordinator) runs `python3 scripts/update_daily.py --print-prompt`, does the research with web search, saves the answer, and runs `--findings <file>`; the saved lookback is in `reference/updater-state.json`. It adds verified items; review file for the rest; hand-curated additions still work via `scripts/add.py`. (old note:) Jay sends a post link to the Coordinator; a chat runs `scripts/add.py` + `scripts/publish.sh`. X/Twitter has no free
  reliable feed, so there is no automatic updater (D-002).
- **Open:** nothing blocking. Optional: a custom domain (Jay buys it; see D-003).
- NOTE (2026-12-17): the laptop LaunchAgent `com.purpledaddy.twoweeks.updater` is confirmed OFF (among the 14 laptop jobs turned off on 12-07). Scheduled task two-weeks-daily runs every day at 05:45. The job runs on newmini from the scheduled task. A run that lists no sources fails and does not move the lookback.
