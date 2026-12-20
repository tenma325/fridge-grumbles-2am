"""The fridge grumbles at 2 AM, and it has kept receipts.

Entry for the make.fun bounty 'What the Fridge Grumbles at 2 AM'
(presidonut, December 2026 run). The brief asks for one line,
at most 139 characters, written as a complaint from a refrigerator
at two in the morning: a door swinging open in the dark, and a
cold voice taking stock of everything it has been putting up with.

This entry lets the fridge do its accounting out loud. Six door
openings in one night, and the entire harvest was a single pickle.
So the fridge announces its new policy: it will bill its owner in
cold air, the one currency it mints all night long, and it will
spend the hours until sunrise judging the leftovers, shelf by
shelf, like a small claims court that hums.

The line is 121 characters, inside the 139 limit, and it keeps
the fridge's voice throughout: weary, precise, faintly legal,
and absolutely not letting the pickle incident go.
"""

from pathlib import Path

ENTRY = (
    "You opened me six times tonight for one pickle, so I am billing "
    "you in cold air and judging your leftovers until sunrise."
)


def grumble_holds(line: str) -> bool:
    """Verify the line is one clean 2 AM fridge complaint.

    The line has to fit the brief's hard limits: a single line
    with no newline inside it, at most 139 characters long, and
    spoken by the fridge itself in the second person, because a
    grumble addressed to nobody is just a fridge humming. It also
    has to keep the three beats that make the joke land: the six
    openings, the one pickle they produced, and the cold-air bill,
    since dropping any one of them leaves a generic complaint.
    """
    return (
        "\n" not in line
        and 0 < len(line) <= 139
        and line.startswith("You opened me six times")
        and "one pickle" in line
        and "billing you in cold air" in line
    )


def pickle_ratio() -> float:
    """Return the pickles obtained per door opening tonight.

    Six openings produced exactly one pickle, so the ratio is a
    miserable one sixth, which is precisely the statistic the
    fridge has been rehearsing since midnight and the entire
    factual basis for the cold-air billing policy announced
    in the entry line above.
    """
    return 1 / 6


def sunrise_clause() -> str:
    """Return the closing threat, from 'and judging' onward.

    Keeping the sunrise clause as its own slice makes it easy
    to check that a later edit never trims the payoff away:
    the leftover judging has to run until sunrise, because a
    fridge that stops judging at 3 AM is a fridge that forgives,
    and this one has made its position very clear.
    """
    return ENTRY[ENTRY.index("and judging"):]


def main() -> None:
    assert grumble_holds(ENTRY), "the fridge grumble must hold"
    assert pickle_ratio() < 0.2  # a truly dismal nightly yield
    assert sunrise_clause().startswith("and judging your leftovers")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
