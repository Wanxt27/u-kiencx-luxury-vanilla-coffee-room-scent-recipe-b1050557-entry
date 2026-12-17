#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = """Velvet Cafe Simmer Pot (room scent only)
750 ml water, 30 g whole coffee beans, lightly cracked, 1 vanilla pod (about 3 g), split and scraped, 15 g dark brown sugar, 1 cinnamon stick (3 g), 5 g cocoa powder, one 5 g strip of orange peel, no white pith.
1. Toast the cracked beans in a dry pan 60 seconds until glossy and fragrant; this rounds the coffee so it never turns harsh.
2. Put everything in a small pot, bring just to a simmer, then hold at the lowest heat, uncovered, 45-60 minutes. Top up with 100 ml hot water whenever it drops below halfway.
3. Switch off, let the steam drift through the room. Never leave it simmering unattended, and never put it on skin.
Scent: warm espresso softened by vanilla cream, brown-sugar caramel, a whisper of orange - a quiet hotel lounge.
"""


def output_dir() -> Path:
    preferred = Path("/output")
    if preferred.is_dir():
        return preferred
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    for required in ("30 g whole coffee beans", "vanilla pod", "room scent only", "never put it on skin"):
        if required not in text:
            raise ValueError(f"recipe is missing: {required}")
    target = output_dir() / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
