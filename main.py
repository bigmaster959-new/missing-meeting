"""The Funniest Excuse for Missing a Meeting.

Writes one English sentence (at most 20 words) to /output/entry.txt:
an excuse an employee could actually say to their boss after
completely forgetting an important meeting. Pure standard library.

Drafts weighed for humor, originality and natural delivery:
- "Sorry, I rehearsed my update so thoroughly that my brain ticked
  the meeting off as already done." (relatable, but the twist is soft)
- "Sorry, I was mentally present all morning; my body just never
  got the calendar invite." (neat, a little too polished to say aloud)
- "I didn't forget the meeting, I just remembered it in a timezone
  where it hadn't happened yet." (timezone excuses feel recycled)
The chosen line spins the mistake instead of denying it: admit the
wrong week, then rebrand lateness as extreme earliness, with the
punchline landing on the final words.
"""

from pathlib import Path

# Polished after a read-aloud pass: contractions and dropping
# "the meeting" make it sound like something said on the spot,
# and the last three words carry the whole twist.
LINE = (
    "Sorry, I had it down for next week, so technically I'm not "
    "late, I'm just seven days early."
)

LIMIT = 150  # gate: 1..150 characters
WORD_LIMIT = 20  # brief: one English sentence, at most 20 words


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert len(LINE.split()) <= WORD_LIMIT, f"line is {len(LINE.split())} words"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)  # echo for local verification; the file is the entry


if __name__ == "__main__":
    main()
