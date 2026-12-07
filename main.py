"""One-line roast of a messy codebase (max 180 characters, one sentence)."""

import os
from pathlib import Path

# Three recognisable messes in one breath, ending on the punchline.
# Tightened from a 171-char first draft: the workaround now has its
# own workaround (a sharper, more specific flaw than the README
# calling it temporary), the mock-tests beat stays, and the dead
# code lands as load-bearing with no clause wasted explaining why.
LINE = (
    "Our 2019 'temporary workaround' has its own workaround, the tests "
    "mock the code they test, and the dead code is load-bearing."
)

MAX_CHARS = 180


def main() -> None:
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is {MAX_CHARS}"
    # One sentence only: the sole full stop is the final character.
    assert LINE.count(".") == 1 and LINE.endswith("."), "no second sentence"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")

    written = entry.read_text(encoding="utf-8")
    assert written == LINE, "read-back does not match the line written"
    assert 1 <= len(written) <= MAX_CHARS and written.strip()
    assert "\n" not in written
    print(f"wrote {len(written)} chars to {entry}: {written}")


if __name__ == "__main__":
    main()
