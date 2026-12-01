"""Pitch a Game in One Line -- entry for make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57.

Writes one game pitch (105 characters) to /output/entry.txt.
Deterministic: stdlib only, no clock, no randomness, no network.
"""

import os

PITCH = "The Weatherman Lies: lie about the forecast live on air, and whatever you say becomes tomorrow's weather."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main():
    # Create /output if missing; overwrite entry.txt only, leave any
    # other files already in /output untouched.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
