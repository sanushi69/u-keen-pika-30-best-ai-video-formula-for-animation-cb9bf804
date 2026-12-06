#!/usr/bin/env python3
"""Entry for make.fun bounty u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes the NINE-LOCK formula (winner of the builder pairwise gate and the
independent TokenRouter second judge) to /output/entry.txt.
"""
import os

FORMULA = (
    "NINE-LOCK FORMULA \u2014 nothing renders until all 9 locks pass.\n"
    "TEMPLATE: '[Pixar-style 3D, 9:16, 24fps] [CHAR] [ACTION] in [PLACE], [LIGHT], camera [MOVE], seed 4177, ref milo_ref.png'\n"
    "1. LOCKS: character sheet (Milo: orange tabby, big green eyes, blue knitted scarf), fixed seed 4177, ref image, one voice, sound plan, music plan, resolution, one style, motion cap \u2014 all written once, pasted verbatim every scene.\n"
    "2. CHAIN: Pika 2.2 + ElevenLabs 'milo_warm' (stability 0.35) + DaVinci Resolve.\n"
    "3. SOUND: one voice/character; rain -18dB, piano 72bpm C-major, Milo meow same voice; stems mixed once, reused.\n"
    "4. QUALITY: 1080x1920, 24fps, Pixar 3D, warm soft light; max 2 moves/scene, motion 0.4.\n"
    "5. PRE-FLIGHT: before each render tick all 9 locks; any fail = fix the prompt, never render anyway.\n"
    "6. SCENES \u2014 Milo & the Rain Lantern: S1 rain walk, lantern dark; S2 gold glow, rain to sparkles; S3 shared light under one umbrella.\n"
    "7. CARRY-OVER: next scene opens on the last frame of the previous one."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-1000 UTF-8 chars.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars"
    assert FORMULA.strip(), "formula must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
