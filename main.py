"""Your Phone at 3%: a one-line comedy entry.

The humour here comes from a quiet reversal. A phone at 3% should be
pleading for a charger, but this one uses its remaining charge to
review its owner instead. After three failed traffic-light checks,
the gadget that exists to confirm someone is human begins to wonder
whether this particular human passes. Keeping that doubt for the very
end lets the line start as a grumble and finish as a judgment.
"""

# The entry itself: a single sentence in the phone's own voice.
# On pacing, the semicolon gives the reader a short pause before the
# punchline arrives. The closing doubt is the part that should linger,
# so nothing is placed after it that might blunt the effect.
ENTRY = (
    "You've failed the 'select all traffic lights' test three times; "
    "I have 3% and I'm starting to doubt you too."
)

OUTPUT_PATH = "/output/entry.txt"


def save_entry() -> None:
    """Write the entry to the output file when the path allows it.

    This is best-effort by design: on a machine where /output is
    missing or read-only, the printed line still counts, so any
    filesystem error here is swallowed on purpose.
    """
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


def main() -> None:
    """Print the entry and, when possible, save it for the judges."""
    # Stdout is the guaranteed channel, so it always happens first.
    print(ENTRY)
    save_entry()


if __name__ == "__main__":
    main()
