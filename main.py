import os

TEXT = """LOCK PIPPA:9yo,round freckled face,amber eyes,black bob+red bow,mustard overalls/teal tee/brown boots,4-head tall,#F2B705/#0E7C7B/#C1272D.
1 REF:front/side/back,6 expressions,4 poses,hands on white;crop face/body/outfit refs.Anchors verbatim.
2 SHOT:[anchors]+[1 action/emotion,3-5s]+[CU/MS/WS,35mm,eye-level]+[place/time,soft key 5600K,2D storybook] Neg:extra fingers,face/outfit change,new char,text,morph.
3 CONTINUITY:same model/seed,ref .75-.9,face LoRA if avail.;next 1st frame=prev last;lock wardrobe/prop hand+size,bg plate;storyboard first;regen if face >5% off ref;match-cut action/eyeline;6f neutral blink between expressions.
4 SOUND:1 voice:bright girl,slight lisp,150wpm,same TTS/clone;dialogue first,animate to it,lip-sync pass(≤80ms offset,lips shut on M/B/P);ambience-24dB,music-18dB ducked,SFX on beat.
5 QC:upscale2x 1080x1920,interp 24fps,deflicker/denoise,fix hands/eyes;H.264 CRF18,AAC192k,-14 LUFS.
FIX drift:↑ref,shorten;outfit:+ref/colors;lips:re-time mouth;flicker:↓motion."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)
    print(f"\n[{len(TEXT)} characters]")

if __name__ == "__main__":
    main()
