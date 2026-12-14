"""Taste of Home: One Line, One Trick.

Revision (2026-12-14 radar run): tightened to verb-first recipe
beats -- char, simmer, lemon -- so the trick reads in two seconds,
kept the sensory detail (steam on glasses) and the emotional
punchline last. One line, under the 200-character cap.
"""

LINE = (
    "Mom's chicken soup: char the onion, simmer slow, lemon at the end, "
    "steam fogging your glasses — forgiveness before you confess."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 200-character cap"
    assert "\n" not in LINE, "one line only"
    print(LINE)


if __name__ == "__main__":
    main()
