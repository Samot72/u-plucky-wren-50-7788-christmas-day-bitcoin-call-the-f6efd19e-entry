"""Christmas Day Bitcoin Call entry.

Writes a short English Bitcoin outlook ending with a single
Christmas Day 2026 price call (range + confidence) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt), with no
trailing newline, per the competition gate (1-800 UTF-8 chars).
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,300, up about 5% in 24 hours, recovering from "
    "the early-December selloff as spot ETF flows stabilize and year-end "
    "tax-loss selling fades. Into Christmas the drivers are ETF inflows, a "
    "quiet macro tape with no Fed meeting until January, and thin holiday "
    "liquidity that amplifies moves both ways. Momentum favors a grind "
    "higher, but $50,000 is heavy psychological resistance and thin books "
    "invite a sharp wick down. Call: BTC closes Christmas Day at "
    "$48,500-$52,000, confidence 60%."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
