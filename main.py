#!/usr/bin/env python3
"""Write the Daily Solana Research Formula entry to /output/entry.txt."""
import os

ENTRY = (
    "DAILY SOLANA FORMULA: 1) 07:00 UTC collect: price/vol CoinGecko+Birdeye "
    "(trend), Helius/Solscan DEX+whale flow (conviction), Coinglass "
    "funding/OI/liqs (leverage risk), X/LunarCrush (narrative). 2) Act only on "
    "confirmation: SOL +/-4%/24h or +/-2%/1h with vol >1.5x 7d avg, whale "
    ">$500k, funding >0.05%/8h, OI +8%/4h, or liqs >$10M; lone spikes="
    "watchlist, not trade. 3) AI verifies 2+ sources, outputs cause, "
    "invalidation, support/resistance. 4) Urgent->Telegram, 08:00 "
    "digest->email; dedupe by hash, 4h cooldown unless signal doubles. "
    "Quiet day: 'no action', log baselines."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
