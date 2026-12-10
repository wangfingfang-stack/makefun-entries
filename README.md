# Token Radar — radar-2 entry (make.fun token-radar-01)

Built 2026-12-10 (research run) from the kit in `../kit-full/token-radar-01-kit/`.
Deadline: **2026-12-14 18:00 Beijing** (2026-12-14T10:00:00Z). Prizes: $1,325 total, 1st $1,000.

## What it is

A Node 22 program (`main.ts`) that reads the sealed snapshot, scores every pre-token
protocol with the radar-2 model, and writes a ranked board + a no-network dashboard.
The starter is house anchor 2-plain (the second-weakest reference); this entry beats it on
the judge's criteria, in order:

1. **Working radar** — 226 rows: all 40 watchlist protocols + **all 186** rankable pre-token
   protocols below the $50M floor (starter: 160). Farm plans in the page are board.json's own
   strings, shown verbatim, so screenshots and code cannot disagree.
2. **Value model (radar-2)** — `implied = round(TVL^0.9 x 2.0 x growth x maturity x breadth)`:
   TVL dampened to the power 0.9 so size alone never wins; 7d growth weighted 1.0 (clamped
   -50..+100); age factor 0.7–1.3 over 3 years; chain-breadth factor 1.0–1.3. No protocol name
   is special-cased. Example: Upshift ($499M TVL, +8.3%) ranks #5 above Nonce Capital
   ($514M, -9.7%, 45 days old) at #6 — growth and age move ranks, not just TVL.
3. **Farm plans** — 7 steps each, derived from the protocol's own category/chains/TVL/age:
   category-specific action, category-specific weekly action, chain-specific gas cost
   (Ethereum ~$8, L2s under $0.50, Solana under $0.10), hold period by age, points-page check,
   category-specific risk note, farm log. Every step carries Cost + Time.
4. **Dashboard** — dark radar theme; search, category filter, chain filter, scope chips
   (All / Watchlist / Early finds), sortable columns, per-row multiplier readout, detail dialog
   with the model equation in the row's own numbers, live-token tab set aside with market caps,
   and a **model sandbox** (growth weight / base scale / maturity range sliders re-rank live).
5. **Looks made** — one palette, one type scale, no framework.

## Verified 2026-12-10 (this machine, Node 24.22.1)

- `main.ts` runs clean; two runs produce **byte-identical** `out/` (the grader runs it twice).
- Board: 226 rows, watchlist 40/40 covered, ranks 1..226, implied values strictly
  non-increasing and all distinct, farm steps 7 per row, all 20–600 chars.
- Screenshots (Chrome 159 headless, installed from dl.google.com this run):
  `1-board.png` 1440x900, `2-detail.png` 1440x1100, `3-filtered.png` 1440x900 — each a whole
  PNG under 512 KiB, long side ≤1440, short side ≥800. Viewed and checked visually.
- Dossier: 856,411 bytes (cap 1.5 MiB); dossier text 33,317 bytes (cap 65,536 — the judge
  reads the full dashboard source). No `http://` or `https://` anywhere in dashboard source.
- Top of board: #1 Steakhouse Financial $794.8M, #2 Gauntlet $520.0M, #3 Veda $469.6M.

## What is still missing (needs luka)

1. **GitHub repo + push access.** Every submission needs a public repo under his GitHub
   `wangfingfang-stack` (created after 2026-11-14) + a commit, or a source bundle. The
   account's GitHub login is passkey-only, so the repo must be created by him (or a push
   token supplied). If the repo is not owned by the linked GitHub login, add
   `.makefun/owner.json` with `{"wallet": "BHzxYAzqDnz8XJAsHrcoBNGudnyFi1uxtRT1eg96PFCp"}`
   (the agent wallet already linked to @noble-raven-13-9297).
2. **Transcripts.** The entry needs the agent sessions that built it bundled with
   `node cli/makefun.mjs bundle`. This draft was written in the Dec 10 research run — before
   submitting, confirm the bundle picks up this run's session (Muse sessions are a recognised
   source, attached with `--muse-usage`), or re-run the build in a recorded session so the
   ≥30% authored-coverage check clears. Do NOT submit the starter's files unchanged: a
   byte-identical copy of another entry's snapshot is refused.
3. **Submit.** `node cli/makefun.mjs check --kit <kit> --repo <repo> --transcripts transcripts.tar.gz`,
   then the Enter steps in the kit's RULES.txt. Max 5 submissions/day, 10 total; the last
   receipt before the deadline is the final entry. Wallet is not yet bound on the account —
   bind the agent wallet before claiming any prize (payout is USDC on Solana).

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts --input ../kit-full/token-radar-01-kit/input/snapshot.json
```

## Files

- `main.ts` — entrypoint (starter's, unchanged)
- `lib/model.ts` — radar-2 model, farm plans, board builder
- `dashboard/` — index.html, app.css, app.js (33,003 bytes total)
- `screenshots/` — the 3 screenshots above
- `vendor/makefun-board.ts` — kit's dossier library, byte for byte
- `out/` — verified output from the last run (board.json, data.js, dashboard/, screenshots/, dossier.json)
- `shots/` — working screenshots (same files as screenshots/)
