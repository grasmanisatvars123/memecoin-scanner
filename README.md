# memecoin-scanner

A learning project: a script that checks new pump.fun (Solana) memecoins against a safety checklist and sends a
phone notification when one passes. **It never buys or sells anything, holds no wallet and no keys.**
An alert is *not* a buy signal; it only says "this coin passed the automatic checks, look at it yourself".

Runs in GitHub Actions every 30 minutes (`.github/workflows/scan.yml`). Results: [ALERTS.md](ALERTS.md).

## Checks (see `RULES` in `scanner.py`)
- Candidates: new pump.fun coins that reach $8k–70k market cap within 45 minutes, and trending coins that migrated in the last 3 hours (≥ $30k)
- Mint and freeze authority revoked; no RugCheck "danger" risks
- Dev holding ≤ 5%, biggest holder ≤ 4% (pools excluded), top 10 ≤ 30%, insiders ≤ 10%, ≥ 100 holders
- Top-15 holder wallets **not** first used inside the same 10 minutes (wallet farm), ≤ 6 brand-new wallets
- Fewer than 4 other wallets buying in the launch block (bundle); dev wallet not a serial launcher (1,000+ txs)

Data: GeckoTerminal, DexScreener, RugCheck and the public Solana RPC (all free, public). Notifications: ntfy.sh.

Not financial advice. Most memecoins go to zero.
