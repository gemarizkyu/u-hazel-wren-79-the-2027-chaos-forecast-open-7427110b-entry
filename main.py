"""One-line forecast of how chaotic the 2027 economic crisis will be.

Writes a single original one-line forecast to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 129 characters, one line, inside the 1-140 gate.
"""

from pathlib import Path

SETUP = "2027:"
SCENE = "the food-bank queue winds past the shuttered bank,"
SUBJECT = "and a laid-off welder tells the camera,"
QUOTE = "'My savings lasted eleven days.'"


def build_forecast() -> str:
    """Assemble the single forecast line from its parts.

    The year anchors it as a forecast of the 2027 economic crisis.
    The scene is one a camera could capture: a food-bank queue
    winding past a shuttered bank branch, need standing where
    credit used to be. The laid-off welder traces the shock to
    jobs, and the quoted figure, eleven days of savings, makes
    the chaos concrete, quotable and easy to repeat in one hearing.
    One precise figure beats a run of vague ones, so the line
    carries a single number and lets the scene do the rest.
    """
    return f"{SETUP} {SCENE} {SUBJECT} {QUOTE}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_forecast()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"forecast line is {len(line)} characters, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("forecast line must be a single line")
    if line != line.strip():
        raise ValueError("forecast line must not start or end with whitespace")
    # Write exactly the forecast line: no trailing newline, so the file
    # holds one line of 1-140 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
