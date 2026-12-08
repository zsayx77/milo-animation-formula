"""MILO FORMULA - Scene-Locked: Milo the Orange Cat & the Rain Lantern.

Writes the animation formula (1-1000 chars) to /output/entry.txt.
Stdlib only; deterministic: the same text on every run.
"""

import os

FORMULA = (
    "MILO FORMULA - Milo the Orange Cat & the Rain Lantern\n"
    "CHARACTER LOCK - paste verbatim every scene: Milo, small orange "
    "tabby, amber eyes, white chest patch, cream belly, pink nose, short tail "
    "with dark-orange rings; kitten proportions, big head, short legs. Never changes.\n"
    "SCENES (5x6s): 1 Rainy street, Milo under awning, ears droop. 2 Milo finds "
    "a paper lantern, warm glow. 3 Milo carries the lantern through puddles, "
    "reflections. 4 Lantern lights a dark alley, Milo's eyes glow. "
    "5 Dawn, rain stops, lantern dims, Milo sleeps beside it.\n"
    "SOUND LOCK: rain -18dB, lantern hum 120Hz sine -24dB, piano C major "
    "70bpm, no dialogue; one meow in scene 2.\n"
    "WORKFLOW: Runway Gen-4 image-to-video 24fps 720p, seed 42 locked > Topaz "
    "Video AI upscale 1080p, denoise 30 > DaVinci Resolve grade: teal shadows, "
    "amber highlights, contrast +12. Camera: 35mm, eye-level, slow dolly-in "
    "0.5m/s. Check frames 1, 72, 144; reject if eyes/whiskers change.\n"
    "NEGATIVE: no extra cats, no text, no morphing, no extra limbs."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print("wrote %s (%d chars)" % (path, len(FORMULA)))


if __name__ == "__main__":
    main()
