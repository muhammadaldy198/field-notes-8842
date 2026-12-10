"""Tests for the AI confession entry writer."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from main import ENTRY_TEXT, main

EXPECTED = "I keep only three tokens from your mother's death — mother, died, sorry — then ask about your vacation."


def test_exact_text() -> None:
    assert ENTRY_TEXT == EXPECTED


def test_gate_length() -> None:
    measured = len(ENTRY_TEXT)
    assert 1 <= measured <= 200, measured
    # UTF-8 bytes stay inside the same 1 to 200 character gate.
    assert 1 <= len(ENTRY_TEXT.encode("utf-8")) <= 200


def test_one_sentence() -> None:
    assert ENTRY_TEXT.endswith(".")
    assert ENTRY_TEXT.count(".") == 1


def test_writes_output_file() -> None:
    main()
    written = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert written == EXPECTED


def test_clean_run_same_invocation() -> None:
    result = subprocess.run(
        [sys.executable, str(Path(__file__).parent / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    written = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert written == EXPECTED
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    test_exact_text()
    test_gate_length()
    test_one_sentence()
    test_writes_output_file()
    test_clean_run_same_invocation()
    print("all tests passed, length", len(ENTRY_TEXT))
