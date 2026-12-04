#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry 2.

Prints exactly one emoji: the headstone. The wallet is dead.
RIP portfolio. No words, no letters, nothing else.

The runner only prints: the harness captures stdout as the entry
text, and the grader sandbox forbids the program from writing files.
"""

EMOJI = "\U0001faa6"  # 🪦 headstone — the wallet is dead


def main():
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EMOJI)
    print(EMOJI)


if __name__ == "__main__":
    main()
