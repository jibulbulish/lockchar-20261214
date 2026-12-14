# SPDX-License-Identifier: MIT
"""Write the lockchar entry: a character-consistency video formula."""
import os

ENTRY = """LOCK PIPPA—9:round face,gap tooth,copper bob+white streak(L),teal coat,mustard scarf,red boots,3.5 heads;#0E6B6E/#E3A008/#B3402A.
1 REF SHEET(law):front/side/back,6 expr,4 poses,flat light.Freeze CHAR block;paste verbatim.
2 SHOT:[CHAR]+[1 action verb]+[cam:locked MS,push-in]+[light:key L,soft]+[style:flat 2D,bold outline].Neg:new face,extra fingers,outfit change,text,morph.
3 CONTINUITY:same seed+ref(wt.8)/shot;LoRA/adapter on sheet if avail;wardrobe/prop check;reuse bgs;last frame=next first;cut on action.
4 SOUND FIRST:record dialogue,1 session;voice:girl 9,bright,lisp,150wpm,same clone+seed.Gen picture to audio(lip-sync),trim to waveform,.3s gaps.Room tone under all;duck music −18dB;SFX on action frame.
5 FINISH:best take→upscale 2×→interpolate 24fps→deflicker→fix hands/eyes/frame→grade to hex.Export 1080×1920 H.264 12Mbps,AAC 320k,−14LUFS.
FIX:drift→↑ref wt,short action;outfit swap→repeat wardrobe,↓motion;voice shift→same clone;flicker→↓motion+deflicker;lips off→regen/cutaway."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
