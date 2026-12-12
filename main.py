"""Emit one loading-screen tip about knees that announce themselves."""

import os

# The whole entry: a single sentence, well under the word cap.
# Thirty-five is when the crackle stops being occasional and starts
# keeping time, so that is the age the tip names.
TIP = (
    "Tip: At 35, your knees unlock the sound-effects pack: "
    "every stair now plays a small drum solo."
)

CHAR_LIMIT = 160
WORD_LIMIT = 25


def check_tip(text):
    """Refuse anything that would fail the gate."""
    if not text.strip():
        raise ValueError("tip is empty")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"tip runs {len(text)} chars, cap is {CHAR_LIMIT}")
    words = text.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(f"tip runs {len(words)} words, cap is {WORD_LIMIT}")


def main():
    check_tip(TIP)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TIP)
    print(f"wrote {len(TIP)} chars / {len(TIP.split())} words to {target}")


if __name__ == "__main__":
    main()
