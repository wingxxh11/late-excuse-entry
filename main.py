"""The funniest one-line excuse for being late.

Ordered judge criteria:
  1. A single sentence that reads as a real excuse for being late
     and carries a funny twist.
  2. Fresh: skips the dog and traffic cliches, unexpected image.
  3. Tight: the funny beat lands once, every word earns its place.
  4. Sayable out loud to a boss, a friend or a date.
  5. Good-natured: pokes at the situation, not at a group.

Each candidate comes from a different mechanism family
(autocorrect as a binding contract, sourdough starter as a
newborn, group-chat plan churn, robot-vacuum rescue, smart-lock
gatekeeper, arguing with the sky) and is scored 0-3 against the
five criteria. The deterministic winner is written as one UTF-8
line to /output/entry.txt for the sealed scorer.
"""

import os

LINES = [
    ("group-chat",
     "I left on time, but the group chat changed the plan four "
     "times, so I attended three wrong versions of tonight first.",
     (3, 3, 2, 3, 2)),
    ("sourdough",
     "Sorry I'm late — my sourdough starter rose ahead of "
     "schedule and I couldn't leave a newborn unattended.",
     (3, 3, 2, 3, 2)),
    ("autocorrect-couch",
     "Sorry I'm late, my phone autocorrected 'on my way' to "
     "'on my couch' and I felt legally bound to honor it.",
     (3, 3, 3, 3, 3)),
    ("weather-argument",
     "Sorry I'm late — my weather app promised 0% rain, so I "
     "stayed outside arguing with the sky until it admitted fault.",
     (3, 3, 2, 2, 2)),
    ("smart-lock",
     "Sorry I'm late, my smart lock demanded a software update "
     "and a little privacy before it would let me leave.",
     (3, 3, 2, 2, 2)),
    ("roomba-distress",
     "Sorry I'm late — my robot vacuum wedged itself under the "
     "couch and beeped like it was filing a missing-person report.",
     (3, 3, 2, 2, 3)),
]


def check_legal(lines):
    """Every candidate must pass the sealed gate on its own."""
    names = [row[0] for row in lines]
    texts = [row[1] for row in lines]
    assert len(lines) >= 5, "need a real field of candidates"
    assert len(set(names)) == len(names), "names must be unique"
    assert len(set(texts)) == len(texts), "texts must be unique"
    for name, text, scores in lines:
        assert 1 <= len(text) <= 160, (name, len(text))
        assert text == text.strip() and "\n" not in text, name
        assert text.strip(), name
        # One sentence: a single terminal period, no other
        # sentence-ending punctuation hiding inside the line.
        assert text.endswith(".") and text.count(".") == 1, name
        assert "!" not in text and "?" not in text, name
        assert len(scores) == 5, name
        assert all(isinstance(s, int) and 0 <= s <= 3
                   for s in scores), name
    return True


def ordering(row):
    """Total first, then freshness, tightness, sayability, heart."""
    c1, c2, c3, c4, c5 = row[2]
    return (c1 + c2 + c3 + c4 + c5, c2, c3, c4, c5, c1)


def pick(lines):
    check_legal(lines)
    best = max(ordering(row) for row in lines)
    tied = [row for row in lines if ordering(row) == best]
    return sorted(tied, key=lambda row: row[0])[0]


def run():
    winner = pick(LINES)
    # Determinism: input order must never change the outcome.
    assert pick(list(reversed(LINES))) == winner
    totals = sorted((sum(row[2]) for row in LINES), reverse=True)
    # The duel winner must lead the runner-up, no tie at top.
    assert totals[0] > totals[1], totals
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(winner[1] + "\n")
    print(winner[0], len(winner[1]), winner[1])


if __name__ == "__main__":
    run()
