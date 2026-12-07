#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — best-reasoned BTC forecast.

Writes one short English analysis of Bitcoin, ending with a concrete
Christmas Day 2026 price call, to /output/entry.txt.

Pure standard library. All prices are the verified closes supplied in the
bounty brief (CoinGecko, 7 Dec 2026); no other figures are invented.
"""

import os

ENTRY = (
    "Bitcoin trades $47,150 on 7 December, up 7% in a day yet 38% below "
    "its $75,776 close of 8 November. The slide was a rush, not a drift: "
    "$60,374 on 26 November to $43,042 on 6 December, a 29% fall in ten "
    "days to a 30-day low, then a sharp bounce of about 10% off that low "
    "-- the shape of a leverage washout, not a slow bleed. What decides "
    "Christmas Day is whether spot ETF buyers return after the crash, and "
    "December's thin liquidity, which lets small flows move price fast. "
    "The 2028 halving still tightens new supply, but it is too far away "
    "to lift December. Call: $52,000 on Christmas Day 2026, range "
    "$47,000-$58,000, 55% confidence. Wrong if: BTC closes a day below "
    "$43,000, or spot ETFs print three straight sessions of net outflows."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 800):
        raise SystemExit(
            "entry must be 1-800 characters, got %d" % len(text)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
