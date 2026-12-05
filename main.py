"""The Headline From Crypto's Last Day — make.fun entry.

Writes one line: the newspaper headline from crypto's last day —
an obituary in classic newspaper voice, dark humor, sharp twist.
Output goes to /output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.

The entry line is 81 characters, one line, UTF-8, no trailing
whitespace beyond the final newline the file write adds.
"""

import os

# Obituary format is the most newspaper voice there is: age, cause
# of death, and the family's statement. The twist — the family
# asking for privacy AND more buy orders — is the sharp point:
# even at crypto's funeral, the holders are still buying. It reads
# like a real headline because it follows the obituary's exact
# structure, and it delivers its point in one line with no
# explanation attached.
# Bitcoin fell to $41,541 on 5 Dec 2026, its lowest since Jan 2024,
# after $3.7B of liquidations; 17 is bitcoin's age in years.
HEADLINE = (
    "Bitcoin, 17, dies of natural causes; family asks for privacy "
    "and more buy orders."
)


def main():
    """Write the single-line headline to the output file.

    Gate checks, done at runtime so a broken entry fails loudly
    instead of submitting silently: UTF-8 text of 1-200 characters,
    not only white space, one line.
    """
    assert 1 <= len(HEADLINE) <= 200, "entry length out of bounds"
    assert HEADLINE.strip(), "entry must not be only whitespace"
    assert "\n" not in HEADLINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
