"""Emit a one-line invented holiday for the make.fun judges.

The sandbox expects the answer at /output/entry.txt. When that folder
is missing, the file lands in ./output instead, so the same command
works locally without any flags or setup.
"""
from pathlib import Path

# Holiday name, colon, then the tiny ritual that marks the occasion.
ENTRY = "Plant Apology Day: water the plant you keep forgetting and say sorry out loud — it has been very patient."
MAX_CHARS = 140

def check(text):
    """Guard the format rules before anything touches disk."""
    assert 1 <= len(text) <= MAX_CHARS, f"bad length: {len(text)}"
    assert "\n" not in text and "\r" not in text, "must stay on one line"
    assert text == text.strip(), "no stray padding at either end"
    label, colon, ritual = text.partition(":")
    assert colon and label.strip(), "need a name before the colon"
    assert ritual.strip(), "celebration description is blank"
    assert text.endswith("."), "finish the sentence with a period"
    assert "  " not in text and "\t" not in text, "tidy the spacing"
    assert all(w[:1].isupper() for w in label.split()), "title-case the name"
    assert len(label.split()) >= 2, "a holiday name needs at least two words"

def destination():
    """Prefer the sandbox path; fall back beside this script."""
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"

def run():
    check(ENTRY)
    target = destination()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)}/{MAX_CHARS} characters, written to {target})")

if __name__ == "__main__":
    run()
