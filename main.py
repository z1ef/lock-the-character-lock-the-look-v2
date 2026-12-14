"""Lock the Character, Lock the Look (v2).

Program/v1 file channel: writes the formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
File output only; the output directory itself is left untouched.
"""

import os

FORMULA = (
    "LOCK-LOOK:MIO,9,bob #3B2A20,teal hoodie #1F8A8A,star clip,"
    "head:body 1:4.Swap [] only.\n"
    "1 SHEET:front/3-4/profile/back+6 expr+4 poses,grey bg,1 light."
    "Anchors:face,eyes,bob #3B2A20,hoodie #1F8A8A,clip right,1:4."
    "CHAR_REF:reuse,never regen.\n"
    "2 PROMPT:'MIO,bob #3B2A20,hoodie #1F8A8A,star clip,"
    "[waves+smiles],MS,push-in,park noon,key left,flat 2D,16:9' "
    "NEG:'new face,hair/outfit change,extra fingers,text,blur,flicker'\n"
    "3 LOCK:same model/ver,seed 4217/char,adapter 0.80,CFG 7.0,"
    "30 steps,3-5s/shot.1st=prev last.Wardrobe/prop/bg locked/scene;"
    "retake=1 change.\n"
    "4 SOUND:1 preset(girl9,bright,150wpm).<=12w/shot,0.3s gaps,"
    "lips shut b/m/p,sync +-2f.Voice -14LUFS,amb -32LUFS,"
    "music -24LUFS ducked,SFX@action.\n"
    "5 QC pass=all:thumbnail face/hair/outfit/hex=sheet;hands 5 "
    "fingers;no flicker.Flicker:lock seed>shorten>deflicker>redo."
    "Upscale2x,30fps if smooth.1080p H264 CRF18 AAC48kHz -14LUFS.\n"
    "6 FIX:drift>adapter+0.05+anchors+closer;hands>crop/hide/regen;"
    "lip>shift +-2f;voice>re-render ALL 1 preset;bg>reuse plate.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
