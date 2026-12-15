"""FaceLock-3: a reusable AI image formula that locks one face, one style
and one light across three scenes. Writes the formula to /output/entry.txt
(the grader's gate: UTF-8 text of 1 to 1000 characters)."""

import os

ENTRY = """FACELOCK-3: same face/style/light, 3 scenes.
FACE LOCK (verbatim): Mara Venn, 34, long oval face, wide-set hazel eyes, straight dark brows, narrow bumped nose, full lower lip, mole left of chin, faint freckles, centre-part black bob to jaw, olive skin, visible pores.
STYLE+LIGHT LOCK: muted gouache, paper grain, teal/ochre/bone only, soft key upper-left 45°, cool right rim, low contrast, 5200K, matte shadows.
TEMPLATE: [FACE]+[STYLE+LIGHT]+{scene}+{pose=standing 3/4}+{wardrobe=ochre coat}+{camera=50mm eye-level waist-up}. Braces change; locks never reworded. New character? Swap only FACE LOCK. Negative: twin, beauty filter, gloss, extra fingers, new colours, noon glare.
SCENES (same Mara+coat): 1) rainy tram stop, umbrella down, glancing left. 2) night market, paper cup in hand. 3) indoors, coat off one shoulder, reading.
CHECK (fail=reroll): mole left of chin? wide-set hazel eyes? bob to jaw? key upper-left, cool rim right? teal/ochre/bone only? grain, matte skin, five fingers?"""


def validate(text: str) -> None:
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only white space"
    for needed in ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE", "SCENES", "CHECK"):
        assert needed in text, f"missing section: {needed}"


def main() -> None:
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters written to {path}]")


if __name__ == "__main__":
    main()
