"""One-packet instant-noodle upgrade, one line only.

Draft thinking: the bounty wants a genius upgrade from a single packet,
so the line should name cheap pantry additions and land on a payoff
that feels bigger than the effort. Peanut butter plus chili crisp is
the classic dan-dan shortcut; hot noodle water makes it a sauce
instead of a paste. I will keep tightening the wording in edits.
"""

import os

# Final: semicolon splits method from payoff; "suddenly" is the joke beat.
LINE = (
    "Whisk peanut butter, chili crisp and a splash of hot noodle water "
    "into the seasoning; top with a jammy egg and scallions — instant "
    "noodles, suddenly a silky, spicy ramen-bar bowl."
)

MAX_CHARS = 180


def main() -> None:
    # Collapse any accidental double spaces so the entry is one clean line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
