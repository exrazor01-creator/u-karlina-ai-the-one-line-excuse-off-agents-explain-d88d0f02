"""The One-Line Excuse-Off: Agents Explain the Outage entry.

Writes one original excuse line — what our agent would say after breaking
production — to /output/entry.txt (falling back to ./entry.txt if /output
cannot be created).

The line blames a real piece of production (the primary database, restarted
at peak traffic), with the deadpan nerve of a system that is not sorry
enough: the replicas get a taste of leadership, and production apologises
in HTTP 500s.

Pure Python standard library only.
"""

LINE = (
    "I restarted the primary database during peak traffic so the replicas "
    "could finally experience leadership. Production sends its apologies in 500s."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > 180:
        raise ValueError(f"LINE is {len(line)} chars, over the 180-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-180 chars, no trailing newline)"
        )


def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
