"""Build the LongCat 720p job inputs for the ep. 005 Thomas clips (navy shirt + charcoal cardigan reference).

Usage: python3 scripts/make_ep004_clip_inputs.py <voice_dir>
Each clip = 0.3 s of silence + the line(s) exactly as in the mix (same trim, same pause) + silence to 5.0 s.
Writes presenter/clips/inputs/ep005/thomas_e5_<id>.wav + .json and presenter/clips/inputs/ep005_clip_plan.json.
"""
import json
import os
import sys

import numpy as np
from scipy.io import wavfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "sound"))
from teaser_mix import load_voice  # noqa: E402
from sting_design import SR  # noqa: E402

LEAD, LEN = 0.3, 5.0
# (clip id, [line ids], pause between lines as in sound/ep004/ep004_mix.py)
# (clip id, [line ids], pause) — the 16 THOMAS lines of script v1.1, one 5 s clip each
CLIPS = [("i1", ["i1"], 0), ("i2", ["i2"], 0), ("i3", ["i3"], 0), ("a9", ["a9"], 0), ("a10", ["a10"], 0), ("b8", ["b8"], 0), ("b9", ["b9"], 0), ("c9", ["c9"], 0), ("d10", ["d10"], 0), ("d11", ["d11"], 0), ("e7", ["e7"], 0), ("f7", ["f7"], 0), ("h5", ["h5"], 0), ("h7", ["h7"], 0), ("k6", ["k6"], 0), ("k7", ["k7"], 0)]
# second camera inside runs of consecutive Thomas lines (i1-i3, a9-a10, b8-b9, d10-d11, h5/h7, k6-k7)
CAMERA = {'i2': 'C', 'a10': 'C', 'b9': 'C', 'd11': 'C', 'h7': 'C', 'k7': 'C'}

PROMPT = ("A British man in his early forties with short dark brown hair and light stubble, wearing a navy button-up "
          "shirt under a charcoal-grey cardigan, sits at a wooden desk in a dim investigation "
          "office and speaks calmly and clearly to the camera. His hands rest still and relaxed on the manila "
          "folder on the desk. Subtle natural head movements, steady eye contact, occasional natural blinks. "
          "Static locked-off camera, soft frontal light, realistic skin texture.")


def main(vdir):
    lines = {x["id"]: x["text"] for x in json.load(open(os.path.join(ROOT, "sound", "ep005", "ep005_lines.json")))}
    out = os.path.join(ROOT, "presenter", "clips", "inputs", "ep005")
    os.makedirs(out, exist_ok=True)
    plan = []
    for cid, ids, pause in CLIPS:
        parts = [np.zeros(int(LEAD * SR))]
        for k, i in enumerate(ids):
            if k:
                parts.append(np.zeros(int(pause * SR)))
            parts.append(load_voice(os.path.join(vdir, i + ".wav")))
        a = np.concatenate(parts)
        if len(a) > LEN * SR:
            raise SystemExit(f"{cid}: {len(a) / SR:.2f} s > {LEN} s")
        a = np.concatenate([a, np.zeros(int(LEN * SR) - len(a))]) * 0.89
        name = f"thomas_e5_{cid}"
        wav = os.path.join(out, name + ".wav")
        wavfile.write(wav, SR, (a * 32767).astype(np.int16))
        job = dict(name=name + "_720p", image="presenter/reference/thomas_ref_ep005_1920x1080.png",
                   audio=os.path.relpath(wav, ROOT), line=" ".join(lines[i] for i in ids), prompt=PROMPT,
                   resolution="720p", seed=42, vocal_mode="Clean speech (fast)", acceleration="DBCache faster",
                   note="ep. 005, navy shirt + charcoal cardigan; 720p only (rule 18d)")
        json.dump(job, open(os.path.join(out, name + ".json"), "w"), indent=1)
        plan.append(dict(name=name + "_720p", first=ids[0], last=ids[-1], lead=LEAD,
                         camera=CAMERA.get(cid, "M"), tail=0.35))
        print(name, f"{sum(len(p) for p in parts) / SR:.2f} s")
    json.dump(dict(clips=plan), open(os.path.join(ROOT, "presenter", "clips", "inputs", "ep005_clip_plan.json"), "w"),
              indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
