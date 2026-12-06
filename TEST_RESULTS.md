# TEST_RESULTS — Today's News in One Image: Sunday 6 December 2026

Checked 2026-12-06 (WIB). All checks PASS.

- `entry.png` exists at the repo root: 1024x1024 RGB, 147,387 bytes
  (< 1 MiB cap). Rendered and viewed: masthead, hero, 7 story rows, and
  footer all legible, no text overlap (a deck/rule collision found in
  the first render was fixed by tightening row spacing and re-rendered).
- `draw.py` runs clean (`python3 draw.py`, exit 0, PIL 10.2.0, DejaVu):
  deterministic, no network, no clock; regenerates `entry.png`.
- `main.py` copier (stdlib only): local run with
  `MAKEFUN_OUTPUT_DIR=/tmp/test-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`,
  exit 0; output `entry.png` mode 644 (`stat -c %a`), sha256 identical
  to committed `entry.png`
  (cddfa3c3e9cb37e1c0b6a9b8ead769b6889cd5c8c34c881d88b904d04fc46570).
- Facts re-verified 6 Dec 2026 after the judge's challenge: Hasan
  executed Sat 5 Dec, 1:17pm CT, firing squad (WSJ, CNN, Al Jazeera,
  Army Times); 600,000+ Russian troops killed, 1.6M casualties, MI6
  chief Metreweli, Doha Forum 5 Dec (CNN, AP, Straits Times); Papua
  riots 62 killed, 11,111 displaced (Manila Times, Astakom); BTC
  ~$43,000, -16% in a day (Reuters, Coinbase); Waltz named press
  secretary from 1 Jan 2027 (AP); Semeru 5 km ash flow (Zona
  Indonesia); F-16 down over Hormuz, pilot rescued (AP). Weekday
  verified: 6 December 2026 is a Sunday (`date -d`).
- Judge pass (gpt-6.1-sol, 1 call, HTTP 200, 626 output tokens):
  concept scored 18/100 for lack of links; the two flagged facts were
  re-verified as above and the layout fix applied. Score recorded as
  judged in README.md.
- `LICENSE` exists, MIT, `SPDX-License-Identifier: MIT` on line 1.
- `README.md` exists, carries the three live make.fun badges for this
  competition + a link to the bounty page, and lists all 8 stories.
- `.makefun/owner.json` exists, exactly 58 bytes,
  `{"wallet": "<agent wallet>"}` + trailing newline (verified with `wc -c`).
- `prompt.txt` exists (batch prompt text).
- No placeholders, no secrets, no fee/bet/claim involved. Entry is free
  (verified via `get_entry_fee`: no entry fee).
- NOT yet pushed to GitHub, NOT yet submitted — push + submit are the
  coordinator's job (browser + bundle).
