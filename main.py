"""make.fun entry: "The One-Sentence Office Joke-Off".

The program writes a single original office joke — exactly one sentence —
to /output/entry.txt. The competition gate accepts 1 to 199 characters of
UTF-8 text, so the entry is length-checked before it is written out.

The joke treats the daily standup as a gym session: the whole team is on
its feet, nobody actually moves, and the only thing getting a workout is
the deadline.
"""

MAX_CHARS = 199

OPENING = "Our standup meeting is the only workout where everyone stands,"
MIDDLE = "nobody moves,"
CLOSER = "and the only thing getting exercised is the deadline."

# Built from named parts so each clause of the one-sentence joke stays
# readable and editable on its own; " ".join() keeps exactly one space
# between the clauses, so the output is a single sentence.
LINE = " ".join([OPENING, MIDDLE, CLOSER])

assert 1 <= len(LINE) <= MAX_CHARS, (
    f"entry is {len(LINE)} characters, gate allows 1-{MAX_CHARS}"
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
