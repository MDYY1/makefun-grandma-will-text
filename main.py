"""Grandma's Funniest One-Liner: writes one line to /output/entry.txt."""
import pathlib

TEXT = "Honey, I'm sending this to all my grandchildren. If you got it, you're still in the will. Love, Grandma."

def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")

write_entry()