import os

ENTRY = """LOCK THE LOOK: same character every shot.
1) SHEET: turnaround (front/side/back/3-4), 6 expressions, hands/feet on grey = REF, frozen. Anchors verbatim: face+mark, hair silhouette+hex, outfit+hex palette, proportions (heads tall), signature prop.
2) SHOT: "[REF anchors] [action+expression], [camera/move], [light], [style], seed fixed, ref .75. Negative: extra fingers, outfit/hair change, text, watermark."
3) CONTINUITY: one seed family (+1/shot); REF always; LoRA (15-25 sheet crops, .7) if supported; wardrobe/prop/background hexes logged; end on held pose, next clip starts there.
4) VOICE: one cloned/TTS preset (pitch/pace/accent); dialogue first, animate to it; lip-sync per line (check plosives); ambience -24dB, music -12dB under speech, SFX on beats.
5) FINISH: denoise, deflicker, inpaint hands/eyes, 24fps interpolation, 2x upscale last; H264 1080p CRF16, AAC 192k.
FIX: drift->ref up/re-seed; outfit swap->anchors first; mushy mouth->short lines; flicker->less motion, deflicker first."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
