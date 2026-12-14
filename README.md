# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/mytlyy0745/u-jackxyz72-lock-the-character-20261214/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/mytlyy0745/u-jackxyz72-lock-the-character-20261214/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)

A reusable AI video formula for keeping an original animated character (Pippa) and her voice consistent across scenes, shots, expressions, and poses — reference sheet and identity anchors, shot prompt template, continuity rules, sound/lip-sync, QC/export, and troubleshooting.

> LOCK PIPPA:9yo,round freckled face,amber eyes,black bob+red bow,mustard overalls/teal tee/brown boots,4-head tall,#F2B705/#0E7C7B/#C1272D.
> 1 REF:front/side/back,6 expressions,4 poses,hands on white;crop face/body/outfit refs.Anchors verbatim.
> 2 SHOT:[anchors]+[1 action/emotion,3-5s]+[CU/MS/WS,35mm,eye-level]+[place/time,soft key 5600K,2D storybook] Neg:extra fingers,face/outfit change,new char,text,morph.
> 3 CONTINUITY:same model/seed,ref .75-.9,face LoRA if avail.;next 1st frame=prev last;lock wardrobe/prop hand+size,bg plate;storyboard first;regen if face >5% off ref;match-cut action/eyeline;6f neutral blink between expressions.
> 4 SOUND:1 voice:bright girl,slight lisp,150wpm,same TTS/clone;dialogue first,animate to it,lip-sync pass(≤80ms offset,lips shut on M/B/P);ambience-24dB,music-18dB ducked,SFX on beat.
> 5 QC:upscale2x 1080x1920,interp 24fps,deflicker/denoise,fix hands/eyes;H.264 CRF18,AAC192k,-14 LUFS.
> FIX drift:↑ref,shorten;outfit:+ref/colors;lips:re-time mouth;flicker:↓motion.

Character count: 999 (limit 1000).

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` (UTF-8), falling back to `./entry.txt` if `/output` is unavailable. Standard library only.
