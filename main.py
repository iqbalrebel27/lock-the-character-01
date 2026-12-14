import os

ENTRY = """LOCK VELA—swap[slots],no redesign
1 SHEET 10 refs,flat light,plain bg:front/¾L/¾R/profile/back full-body+smile/speak/frown.Anchor:"Vela,9,round face,amber eyes,teal bob#0E7C86,goggles forehead,coral scarf#FF6B4A,cream overalls,3.5 heads."Paste verbatim;never edit hair/eyes/outfit/palette.
2 PROMPT in order:[anchor][action+expression][CU/MS/WS+lens+move][place/time][light][soft2D clean-line]NEG:new face,morph,extra fingers,text.
3 LOCK:still first→image-to-video;refs face.8/body.5/style.3 or LoRA.7;seed2714,log all;lock wardrobe/props/bg;chain prior last frame→next,keep eyeline/direction.
4 VOICE:1 voice ID,pitch0,rate.95,same mic/room;VO first,≤12 words/line,.3s pauses;lip-sync CU/MS;ambience-28dB,music-18 duck-6 under VO,SFX on action.
5 QC:reject face/hand/palette drift,flicker;deflicker→interpolate12→24fps→upscale1080p last;H.264/24fps/16Mbps,AAC192k,-14LUFS.
6 FIX:drift→↑ref,reuse sheet not last clip;outfit swap→restate anchor+wardrobe ref;lips off→VO±2f;flicker→↓motion,deflicker."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    for token in ("SHEET", "PROMPT", "NEG:", "LoRA", "seed2714", "VOICE",
                  "lip-sync", "QC:", "upscale1080p", "FIX:"):
        assert token in ENTRY, token
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
