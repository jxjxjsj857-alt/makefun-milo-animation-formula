#!/usr/bin/env python3
"""Write the scene-locked Milo animation formula to /output/entry.txt.

The formula is a fixed text (999 chars incl. trailing newline, inside the
1-1000 gate): a verbatim prompt template, a character lock, the four scenes,
a sound lock, a concrete workflow/toolchain with settings, and visual
language for "Milo the Orange Cat and the Rain Lantern". Deterministic:
no input, no network, no randomness, no time.
"""

import os

TEXT = """MILO FORMULA: Milo the Orange Cat and the Rain Lantern.
PROMPT (same every scene; only [SETTING]/[ACTION] change): "Milo, orange tabby kitten, round face, amber eyes, white chest, pink nose, dark-tipped tail; same proportions/palette #E8833A/#F5E6D3, seed 42, ref milo_ref.png; [SETTING]; [ACTION]; rain, wet stone, lantern glow."
CHARACTER LOCK: that cat line is identical in all 4 scenes; same seed, ref, angle.
SCENES: 1 Rainy street, Milo finds the lantern. 2 Lantern shop, keeper lights it. 3 Alley chase, glow grows in heavier rain. 4 Home, Milo sleeps by the lantern.
SOUND LOCK: rain -18dB all scenes; lantern hum 220Hz -24dB, never off; piano 72bpm -12dB; one meow sample.
WORKFLOW: storyboard 4 scenes; Runway Gen-4 24fps 1280x720, seed 42, motion 5, camera locked; Topaz 2x; mix in DaVinci Resolve at those levels; grade teal shadows/warm highlights, LUT lantern-warm; QC each cut vs milo_ref.png.
VISUAL: blue rainy night vs golden lantern light; shallow depth; push-in; 180° rule kept.
"""


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
