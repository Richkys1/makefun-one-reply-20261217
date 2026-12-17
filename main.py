# SPDX-License-Identifier: MIT
"""Write the one reply that ends the group chat.

The trick is not winning the argument. It is making the next
message so awkward to send that nobody wants to send it:
whoever keeps typing has to explain the whole mess, out loud,
to Grandma, while out of breath on the stairs.
"""

from pathlib import Path

ENTRY = (
    "Whoever replies next has to voice-note Grandma the whole "
    "argument from the top — while walking upstairs."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280
    assert len(text.split()) <= 25
    output_path().write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
