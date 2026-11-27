import os
from pathlib import Path

LINE = (
    "Spillhold: the frozen second between knocking something over "
    "and hearing it hit the floor."
)

assert 1 <= len(LINE) <= 140, "the gate allows at most 140 characters"
assert LINE.count(":") == 1, "one word and one definition line"

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
