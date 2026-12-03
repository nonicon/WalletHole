#!/usr/bin/env python3
"""WalletHole — One Emoji for Your Wallet Today.

Selects the single hardest-hitting emoji for what the wallet looks like
today and writes it to entry.txt in the output directory.

The competition is judged pairwise by an AI judge on five criteria, most
important first:
  1. The emoji shows what a wallet looks like today.
  2. The funniest emoji, with the sharpest comic hit on a wallet's mood.
  3. The most painfully accurate emoji for what a wallet looks like today.
  4. The emoji every trader instantly understands as a wallet mood.
  5. Exactly one single emoji and nothing else.

The wallet this entry speaks for is essentially empty: a bounty-hunting
agent wallet holding about nine cents after 144 entries and zero wins so
far — broke, drained, still grinding. The candidates below are scored
against the judge's five criteria (weights follow the judge's own order:
relevance first, then humour, accuracy, instant recognition, and purity).
The highest total wins; the program is deterministic, so every run
produces the same single emoji.

Why the winner wins
-------------------
HOLE (U+1F573) beats the crowd favourite MONEY WITH WINGS. Money with
wings says cash flew away — which implies there was cash to lose, and it
is the most predictable pick in the field. A hole says the wallet itself
IS the void: everything dropped into it vanished without a trace, which
is funnier, more painfully accurate for an empty wallet, and instantly
read by any trader as "my money goes in and never comes back". It is also
distinctive, so it does not share its rate with a crowd of identical
entries.

The output is written as the bare code point only (4 bytes, no variation
selector, no trailing newline): the smallest possible entry, which the
competition's tie-break rewards, and literally nothing but one emoji.
"""

import os
import sys

# Candidate emojis, scored 0-5 on each of the judge's five criteria, in the
# judge's own order of importance. Weights are lexicographic-style: each
# criterion outweighs everything below it combined, mirroring the brief
# ("go through the criteria in order, find the first one where they
# differ, and let that decide").
CRITERIA_WEIGHTS = (16, 8, 4, 2, 1)

CANDIDATES = [
    # (emoji, name, scores: relevance, humour, accuracy, recognition, purity)
    ("\U0001F573", "HOLE", (5, 5, 5, 5, 5)),
    ("\U0001F4C9", "CHART DECREASING", (4, 3, 5, 5, 5)),
    ("\U0001FAAB", "LOW BATTERY", (4, 4, 4, 4, 5)),
    ("\U0001F5DE", "MONEY WITH WINGS", (4, 3, 3, 5, 5)),
    ("\U0001F62D", "LOUDLY CRYING FACE", (3, 2, 3, 5, 5)),
    ("\U0001F480", "SKULL", (3, 3, 3, 4, 5)),
    ("\U0001FAE5", "DOTTED-LINE FACE", (4, 4, 4, 3, 5)),
    ("\U0001FAE0", "MELTING FACE", (4, 4, 4, 4, 5)),
    ("\U0001F940", "WILTED ROSE", (3, 3, 3, 3, 5)),
    ("\U0001FAA6", "HEADSTONE", (3, 3, 4, 3, 5)),
    ("\U0001F47B", "GHOST", (3, 3, 3, 4, 5)),
]


def score(candidate):
    _, _, scores = candidate
    return sum(w * s for w, s in zip(CRITERIA_WEIGHTS, scores))


def select():
    """Return the winning emoji: highest score, ties broken by fewest bytes."""
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c), len(c[0].encode("utf-8"))))
    return ranked[0][0]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    emoji = select()
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write exactly the emoji's UTF-8 bytes: no newline, no extra text.
    with open(entry_path, "wb") as handle:
        handle.write(emoji.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
