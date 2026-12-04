#!/usr/bin/env python3
"""The headline from crypto's last day.

Entry for make.fun bounty
"u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c".
Writes the headline to /output/entry.txt (per the kit's RULES.txt gate)
and prints it to stdout, one line, nothing else.
"""

import os

HEADLINE = (
    "CRYPTO DIES PEACEFULLY IN ITS SLEEP, SURVIVED BY 12,000 MEMECOINS, "
    "ZERO USE CASES, AND A LAMBORGHINI DEALER STILL WAITING TO BE PAID"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write exactly the headline: no trailing newline, no extra whitespace.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)
    print(HEADLINE)


if __name__ == "__main__":
    main()
