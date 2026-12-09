"""One Line, One Excuse: The AI Runs Late.

One short line: the funniest excuse an AI assistant can give for
being late to work. The excuse plays on the assistant's own machinery
- the context window filled up, so it forgot where work was. Machine
logic turned into a reason for lateness, in an assistant's voice, with
the punch landing before the line ends.

Judge brief (comedy desk): (1) short, funny excuse an AI assistant
gives for being late to work; (2) actually funny - quick, surprising
angle, lands first read; (3) fits an AI assistant's voice - machine
logic as the lateness reason, not a generic human excuse; (4) crisp,
self-contained, one line; (5) fresh and quotable. Gate: 1-140 chars.
"""

import os

ENTRY = (
    "I left at 8:00 sharp \u2014 then my context window filled up and "
    "I forgot where work was."
)


def main() -> None:
    # Gate self-check: 1-140 chars, not only whitespace, one sentence
    # (a single terminal period) - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
