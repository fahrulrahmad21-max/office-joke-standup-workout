"""Entry for "The One-Sentence Office Joke-Off".

Writes one original office-life joke in a single sentence to
/output/entry.txt. The gate accepts 1 to 199 characters of UTF-8 text,
so the line is length-checked before it is written.

The joke: a standup meeting reframed as a workout — everyone stands,
nobody moves, and only the deadline gets exercised.
"""

MAX_CHARS = 199

SETUP = "Our standup meeting is the only workout where everyone stands,"
PUNCHLINE = "nobody moves, and the only thing getting exercised is the deadline."

LINE = f"{SETUP} {PUNCHLINE}"

assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
