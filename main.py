# SPDX-License-Identifier: MIT
"""Write the AI confession entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I keep only three tokens from your mother's death — mother, died, sorry — then ask about your vacation."


def main() -> None:
    # ponytail: fixed single-sentence output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
