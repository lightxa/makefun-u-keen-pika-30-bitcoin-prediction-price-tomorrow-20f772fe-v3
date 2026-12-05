"""Bitcoin price forecast for the close of Sunday 6 December 2026.

Variant 3 of the make.fun "Bitcoin Prediction Price Tomorrow" entry.

Call: continuation, not a bounce. Bitcoin sits at $43,596 after falling
17.4% in 24 hours and breaking below $46,000. The 3 December crash
liquidated about $2.64B and broke $50,000, then $46,000. Forced selling
is still running and no buyer base has formed above $40,000, so momentum
drags price toward the $40,000 magnet, but at a slower pace now that the
biggest liquidation flush is done. The close lands at $41,500, just above
the $40,000 floor. The call is wrong if Bitcoin reclaims $46,000.

Pure standard library, deterministic, no network at runtime. Writes the
forecast text to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

FORECAST = (
    "Bitcoin closes 6 December at $41,500. The 3 December crash liquidated "
    "$2.64B, broke $50,000, then $46,000, and forced selling still runs with "
    "no buyer base above $40,000, so momentum drags price toward the "
    "$40,000 magnet at a slower pace. Wrong if BTC reclaims $46,000."
)


def output_path():
    """Return the path of the entry file, honouring $OUTPUT_DIR."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    """Write the forecast to the entry file and report its length."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = FORECAST.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(
            "forecast must be 1 to 280 characters, got %d" % len(text)
        )
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    print(text)


if __name__ == "__main__":
    main()
