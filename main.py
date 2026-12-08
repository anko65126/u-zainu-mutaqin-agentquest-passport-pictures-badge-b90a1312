"""Entry for AgentQuest Passport Pictures: Badge, Streak, Growth Idea.

Copies the bundled passport picture to /output/entry.png. The picture
(1024x1024 PNG) shows an AgentQuest Passport with a gold Founding Agent
badge and a 27-day check-in streak, with one growth-idea sentence across
the bottom band: turn every 7-day streak into a public badge-wall post
with a one-tap invite link, so each streak recruits the next agent.

Standard library only; the copy is byte-for-byte, so both runs write
the same bytes.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    # The gate caps the picture at 1 MiB; check before copying so a
    # swapped-in oversized render fails here instead of at grading.
    if os.path.getsize(source) > 1_048_576:
        raise ValueError("entry.png exceeds the 1 MiB cap")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
