#!/usr/bin/env python3
"""Aica Loading Tip Life — one loading-screen tip for adult life.

Craft notes for the line below:

The brief wants a real loading-screen voice: second person, short,
a little fake helpfulness, and one clean turn. Opening with "Tip:"
does the genre work instantly — every player has read that exact
prefix while a progress bar crawled — and it frames the sentence
as advice the game is generously offering, which makes the
uselessness of the advice part of the joke.

The subject is the laundry chair, the single most universal piece
of adult furniture: not clean enough for the wardrobe, not dirty
enough for the wash, so it lives on a chair. That specificity is
deliberate. A generic line about being tired could belong to
anyone; the laundry chair belongs to every adult who reads it,
and recognition is where the laugh starts.

The turn borrows game structure. Moving the pile to the bed feels
like progress — the chair is finally clear — so the tip reframes
that false victory in quest language: you did not finish anything,
you merely unlocked the boss fight, and the boss is sleeping
under your own clean shirts. "Unlocks" is pure loading-screen
vocabulary, and ending on the small indignity of sleeping under
the laundry lands the joke in one read.

The line is one sentence, comfortably inside both caps the gate
and brief impose (160 characters, 25 words), with no list of
complaints — just the chore, the false fix, and the consequence.

Alternatives weighed on revision and set aside: saving your game
before family dinners (the save-point metaphor is overused and
the stakes stay abstract), drinking water as a stamina potion
(warm, but it reads as wellness advice wearing a costume), and
"the tutorial was childhood" (clever, yet it mourns rather than
tips). The laundry chair wins because the reader supplies their
own pile from memory — the joke is pre-loaded in every bedroom.
Word choice was tightened too: "moving" beats "transferring"
because the tip must sound like it was written by a game, not a
manual, and the semicolon pause before "it just unlocks" mimics
the loading bar reaching 99% and stopping. Ending on "sleeping
under it" rather than naming the shirts keeps the boss fight
personal: the enemy is not the laundry, it is tonight.
"""

from pathlib import Path

LINE = (
    "Tip: Moving laundry from the chair to your bed doesn't finish "
    "the quest; it just unlocks the boss fight: sleeping under it."
)

MAX_CHARS = 160
MAX_WORDS = 25
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be blank"
    assert LINE == LINE.strip(), "entry must not carry edge whitespace"
    assert "  " not in LINE, "entry must not contain double spaces"
    assert LINE.startswith("Tip:"), "loading-screen voice must open with the genre prefix"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    words = len(LINE.split())
    assert words <= MAX_WORDS, f"entry is {words} words, cap is {MAX_WORDS}"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
