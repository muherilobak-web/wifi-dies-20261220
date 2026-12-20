import os
import stat

ENTRY = (
    "I'll teach the cat Morse code, charge the neighbors one cookie per "
    "blinked message, and retire on cookie profits when she blinks faster "
    "than our Wi-Fi ever loaded a page."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if "\n" in text or "http" in text.lower() or "www." in text.lower():
        raise ValueError("entry must be one line with no links")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
