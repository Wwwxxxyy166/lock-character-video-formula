"""Write the make.fun entry text to /output/entry.txt."""

import os

ENTRY = "1) Character sheet first: front/side/back, 6 expressions, fixed palette hex codes, outfit, hair, proportions, one signature prop; save as CHAR_REF. 2) Identity anchors in every prompt: same face shape, hair colour/style, outfit, palette, prop; never rename or restyle. 3) Shot template: 'CHAR_REF character, [action], [setting], [camera: wide/medium/close-up + movement], [lighting], [style], consistent character design, same outfit and palette'. 4) Negative: 'different person, changed hairstyle, new outfit, extra fingers, text, watermark'. 5) Voice: one fixed voice ID, same pitch/speed; record all lines in one pass. 6) Continuity: reuse seed + CHAR_REF image each scene, end each clip on a pose the next clip starts from, check face/outfit/prop against sheet before accepting."
LIMIT = 1000


def main() -> None:
    if len(ENTRY) > LIMIT:
        raise ValueError(f"Entry is {len(ENTRY)} chars, over the {LIMIT}-char limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
