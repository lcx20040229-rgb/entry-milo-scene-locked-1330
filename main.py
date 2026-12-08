"""Scene-Locked: The Milo Animation Formula — LOCK-4.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
"""

import os

ENTRY = """LOCK-4
TPL: [STYLE]+[CHAR]+[ACTION]+[SET]+[LIGHT]+[CAM]+[MOTION]
CHAIN: Midjourney v6 --iw 2 --seed 42>Runway Gen-4 img2vid(cref)>ElevenLabs>CapCut
FLOW: 1 sheet+3-view refs 2 still/scene, check sheet, fail=re-roll 3 5s video motion 3/10 4 voice+SFX+score 5 QC
CHAR: Milo=small orange tabby, big green eyes, blue knitted scarf; same words+seed 42+ref/scene
SOUND: rain -18dB; lantern hum 60Hz -24dB; piano 72bpm C maj 8-bar; Milo meow='Milo-warm' only; SFX steps+click
LOOK: 9:16 720x1280, 24fps, Pixar 3D, soft warm light, slow push-in, no jump cuts
S1: Pixar 3D+Milo, orange tabby, blue scarf+walks head down, ears wet+grey-blue rainy alley+cold dim+eye-level push-in+motion 3
S2: Pixar 3D+Milo+holds lantern, gold flares+same alley, rain to gold sparkles+gold glow+push-in+motion 3
S3: Pixar 3D+Milo+friends under umbrella, light on faces+warm night street+soft warm light+push-in+motion 3
CARRY: last frame S(n)=first frame S(n+1); recheck sheet/seed/voice/sound/scene; fix drift in stills"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
