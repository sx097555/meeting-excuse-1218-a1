"""The Funniest Excuse for Missing a Meeting — make.fun entry.

Task: one short line, a single English sentence of at most 20
words and 1-150 characters, written to /output/entry.txt — the
funniest excuse an employee could actually say to their boss
after completely forgetting an important meeting.
Judge criteria (pairwise): humor first, then originality, then
how naturally the words would come out of a real person's mouth.

Three candidates drafted (each one sentence, <=20 words):

A. "Sorry, I joined five minutes early, felt suspiciously
   punctual, checked the date, and talked myself into tomorrow."
B. "I set three reminders, then spent the meeting explaining to
   my phone why I was ignoring all three."
C. "I walked to the meeting room, saw my own empty chair,
   assumed I was early, and left for coffee."

Pairwise comparison against the judge criteria:
- A vs B: B is vivid and self-owning, but arguing with a phone
  is a slightly staged image to say out loud to a boss. A starts
  like a real apology, and "suspiciously punctual" turns being
  on time into the problem — the twist is instant, original,
  and the punchline lands on the final word, "tomorrow". A wins.
- A vs C: C has a clean visual and a dry coffee ending, but the
  logic wobbles (an empty chair in an empty room proves little)
  and it reads more like a story than an excuse. A is tighter,
  more quotable, and sounds exactly like a sheepish confession.
  A wins.
- B vs C: B is funnier and more specific; C is more natural.
  Neither matches A's reversal, where competence itself talks
  the employee out of showing up.

Winner: A. It avoids the worn-out alarm/traffic/dog excuses,
makes the employee the sole culprit, and ends on the one-word
punchline that explains the whole absence.

Revision pass: changed "joined" to "arrived" (works for both a
room and a call, and sounds more like spoken apology) and added
"confidently" before "talked myself into tomorrow" — the extra
beat makes the self-sabotage deliberate rather than accidental,
which sharpens the joke while staying at 18 words.
"""

import os

ENTRY = (
    "Sorry, I arrived five minutes early, felt suspiciously "
    "punctual, checked the date, and confidently talked myself "
    "into tomorrow."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 150, f"entry length {len(ENTRY)} out of range"
    assert len(ENTRY.split()) <= 20, f"entry has {len(ENTRY.split())} words"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
