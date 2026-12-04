"""Entry for "The One-Sentence Office Joke-Off".

Writes one original office-life joke in a single sentence to
/output/entry.txt. The gate accepts 1 to 199 characters of UTF-8 text.
"""

LINE = (
    "Our standup meeting is the only workout where everyone stands, "
    "nobody moves, and the only thing getting exercised is the deadline."
)

assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, limit 199"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
