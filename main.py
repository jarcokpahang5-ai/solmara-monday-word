#!/usr/bin/env python3
"""One Word Monday: the single best word for a Monday.

Monday is not the end of the weekend. It is the weekly reboot:
everything restarts, the slate wipes clean, and the week boots up
again. So the word is Rebootday -- the day the week restarts.
"""

# The word, built from its two halves: what the week does on a
# Monday (reboot) plus the day it happens on.
_WEEKLY_RESET = "Reboot"
_DAY = "day"

WORD = _WEEKLY_RESET + _DAY


def validate_word(word: str) -> str:
    """A one-word answer must be exactly one token: no spaces, no
    punctuation, no trailing newline in the value itself."""
    if not word.isalpha():
        raise ValueError("the Monday word must be a single alphabetic word")
    return word


def main() -> None:
    print(validate_word(WORD))


if __name__ == "__main__":
    main()
